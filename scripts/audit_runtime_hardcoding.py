#!/usr/bin/env python3
"""Read-only candidate scan of immutable Git source objects, not a compliance verdict.

Use --repo on an approved checkout, --ref on its current reviewed revision.
No working-tree writes, network fetches, code execution, secret values or line text.
Partial clones with absent objects report missing coverage explicitly.
"""
import argparse, collections, hashlib, json, os, re, subprocess, sys
from pathlib import Path
exclude=re.compile(r'(^|/)(node_modules|vendor|third_party|third-party|target|dist|build|\.next|coverage|__pycache__|artifacts|assets|public/media|static/media|Library|Temp|obj|bin)(/|$)',re.I)
source=re.compile(r'\.(rs|py|js|mjs|cjs|jsx|ts|tsx|go|java|kt|kts|cs|cpp|cc|c|h|hpp|gd|sh|bash|ps1|bat|cmd|php|rb|vue|svelte|sql|toml|yaml|yml|json|ini|conf|service|html|css|swift|dart|lua)$',re.I)
config=re.compile(r'(^|/)(Dockerfile[^/]*|Makefile|CMakeLists\.txt|\.env\.example|\.env\.sample)$',re.I)
private=re.compile(r'(^|/)(\.env(?:\..*)?|credentials?[^/]*|secrets?[^/]*|.*\.pem|.*\.key|.*\.p12|.*\.pfx)$',re.I)
test=re.compile(r'(^|/)(test[s]?|spec[s]?|fixtures?|qa|examples?|demo[s]?|docs?|research|benchmarks?)(/|$)|(^|/)(test_|qa[-_]|.*[._]test\.|.*[._]spec\.)',re.I)
lock=re.compile(r'(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|Cargo\.lock|composer\.lock|.*\.min\.js|.*\.map)$',re.I)
patterns={
 'machine_path':re.compile(r'(/home/(?:master|ubuntu|runner)/|/mnt/(?:data|disk\d*)/|[A-Za-z]:\\\\(?:Users|projects|Code|Zoria|dev)\\\\|/Users/[^/\s]+/)'),
 'device_identity':re.compile(r'\b(?:emulator-\d{4}|R5C[A-Z0-9]{7,}|dev-[a-f0-9]{24,})\b'),
 'private_network':re.compile(r'\b(?:192\.168\.\d{1,3}\.\d{1,3}|10\.\d{1,3}\.\d{1,3}\.\d{1,3}|172\.(?:1[6-9]|2\d|3[01])\.\d{1,3}\.\d{1,3})\b'),
 'fixed_port':re.compile(r'(?:localhost|127\.0\.0\.1):\d{2,5}\b|\b(?:PORT|port)\s*[:=]\s*\d{2,5}\b'),
 'fixed_business_limit':re.compile(r'\b(?:max[_A-Z-]*(?:devices|users|items|batch|workers|concurrency|results|tasks|retries)|(?:device|user|batch|queue|worker|concurrency)[_A-Z-]*(?:limit|capacity|count)|MAX_(?:DEVICES|USERS|ITEMS|BATCH|WORKERS|CONCURRENCY|RESULTS|TASKS|RETRIES))\b\s*(?::\s*[^=;]+)?\s*=\s*\d+|(?:\.chunks\(|\.slice\(0,\s*|\.take\()\s*\d+\b',re.I),
 'service_url':re.compile(r'https?://(?:[a-zA-Z0-9-]+\.)+(?:devcontrol\.dev|zoryvia\.dev|socthink\.cn|playmore\.[a-z]+)|https?://(?:devcontrol\.dev|zoryvia\.dev|socthink\.cn)\b'),
 'secret_literal_candidate':re.compile(r'(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|password|private[_-]?key)\b\s*[:=]\s*[\'\"][^\'\"\s]{12,}[\'\"]'),
}

ENV = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0", GIT_TERMINAL_PROMPT="0")

def selected(path, size):
    return ((size is None or 0 < size <= 262144) and not path.startswith((".claude/sessions/", ".codex/sessions/"))
            and (source.search(path) or config.search(path)) and not exclude.search(path)
            and not lock.search(path) and (not private.search(path) or config.search(path)))

def scan_blob(data, path, sha):
    if hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != sha:
        raise ValueError("Git object digest mismatch")
    if b"\0" in data:
        return None
    counts = collections.Counter()
    examples = []
    for number, line in enumerate(data.decode("utf-8", errors="replace").splitlines(), 1):
        for kind, regex in patterns.items():
            if regex.search(line):
                counts[kind] += 1
                if counts[kind] <= 5:
                    examples.append({"kind": kind, "line": number})
    if not counts:
        return None
    return {"path": path, "scope": "test_doc" if test.search(path) else "runtime_candidate", "counts": dict(counts), "examples": examples}

def audit(repo, ref):
    cmd = ["git", "-C", str(repo)]
    def git(*args):
        return subprocess.run(cmd + list(args), env=ENV, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE).stdout
    tree = git("rev-parse", "--verify", "--end-of-options", ref+"^{tree}").decode().strip()
    entries = []
    unknown_sizes = []
    for record in git("ls-tree", "-r", "-l", "-z", tree).split(b"\0"):
        if not record:
            continue
        info, rawpath = record.split(b"\t", 1)
        mode, kind, sha, size = info.split()
        path = os.fsdecode(rawpath)
        if kind != b"blob" or mode == b"120000":
            continue
        n = int(size) if size.isdigit() else None
        if selected(path, n):
            if n is None:
                unknown_sizes.append(path)
            else:
                entries.append((path, sha.decode(), n))
    hits, missing, scanned = [], list(unknown_sizes), 0
    p = subprocess.Popen(cmd+["cat-file", "--batch"], env=ENV, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        for path, sha, size in entries:
            p.stdin.write(sha.encode()+b"\n"); p.stdin.flush()
            header = p.stdout.readline().split()
            if len(header)==2 and header[1]==b"missing":
                missing.append(path); continue
            if len(header)!=3 or header[1]!=b"blob" or int(header[2])!=size:
                raise ValueError("Unexpected Git object response")
            data = p.stdout.read(size)
            if p.stdout.read(1)!=b"\n":
                raise ValueError("Truncated Git object")
            hit=scan_blob(data,path,sha)
            if hit: hits.append(hit)
            scanned+=1
    finally:
        p.stdin.close()
        try: p.wait(timeout=5)
        except subprocess.TimeoutExpired: p.kill(); p.wait()
    return {"tree_sha":tree,"eligible":len(entries)+len(unknown_sizes),"scanned":scanned,"missing":missing,"findings":hits,"status":"candidate_scan_complete" if not missing else "candidate_scan_partial"}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo",type=Path,required=True)
    parser.add_argument("--ref",default="HEAD")
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    result=audit(args.repo,args.ref)
    encoded=json.dumps(result,indent=2,ensure_ascii=True)+"\n"
    if args.output: args.output.write_text(encoded,encoding="utf-8")
    else: print(encoded,end="")
    return 2 if result["missing"] else 0

if __name__=="__main__":
    raise SystemExit(main())
