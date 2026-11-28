# EXP-053: Historical short-form video pipeline feasibility

Date: 2026-11-29  
Status: Preliminary feasibility record; no model installation, production release, or channel publication.

## Problem and customer value

A user-supplied X post proposed a faceless English-language historical-story Shorts channel, using real events, counter-intuitive hooks, suspenseful narration, and cinematic AI visuals. The post's channel-growth figures are creator-reported and were not independently verified in this experiment.

The product hypothesis is that a repeatable, evidence-led pipeline can turn verified historical research into compelling 60–90 second videos at a sustainable marginal cost. Views and claimed channel growth are not revenue evidence; market validation must measure actual retention, subscriber conversion, and monetization.

## Problem localization and baseline

The first prototype was generated on the Z890 through the approved Zoria Agent path.

- Device: `master-MS-iCraft-Z890-Arctic`, Zoria Agent 3.2.0.
- GPU: NVIDIA RTX 5070 Ti, 16,303 MiB total; a read-only snapshot showed 5,053 MiB used and 10,879 MiB free.
- Data volume: `/mnt/disk1`, 15 TB total with 5.6 TB free at the time of inspection.
- Runtime: system `python3` is 3.14.4; a user-local Python 3.10 executable is available.
- `ffmpeg`, `ffprobe`, and `espeak-ng` are installed.
- The expected ComfyUI port 8188 and Ollama port 11434 had no TCP listener during the check. An `ollama serve` process existed, but the expected endpoint did not answer.
- A separate ComfyUI process was listening only on `127.0.0.1:18766`; its command line showed an H3 Studio music-generation workspace, `--lowvram`, `--disable-all-custom-nodes`, and a whitelist limited to `comfyui-plenio-music`. It is not the video-generation environment and must not be repurposed or reconfigured for this experiment.

### Reproducible baseline result

A six-scene prototype about John Snow and the 1854 Broad Street cholera outbreak was assembled with programmatically drawn static illustrations, local eSpeak narration, and FFmpeg.

- Output: `/tmp/zoria-history-pilot-20261128/broad-street-pilot.mp4`.
- Duration: 69.4759 seconds.
- Frame: 720 × 1280, 24 fps.
- Streams: H.264 video + AAC audio.
- Size: 4,511,449 bytes.
- Full FFmpeg decode check: `DECODE_OK`.
- SHA-256: `b07179e42fc82b63f9697c6458fabba8516d5bdd9ac540c38d241680999f0764`.

This proves only that a basic local script can assemble a valid vertical MP4. It does **not** prove cinematic visual quality, natural voice quality, motion continuity, audience demand, or production readiness. The eSpeak voice is a diagnostic fallback, not an acceptable final narrator.

An Edge TTS test returned HTTP 403 (`Invalid response status`). This is one observed failed request, not proof that the service is universally unavailable. Do not blindly retry or make a remote service the unattended production dependency without a reliable qualification test.

## External research and approach comparison

Research sources were checked against official project documentation, repositories, and model cards on 2026-11-29.

| Candidate | Evidence and fit | Decision |
|---|---|---|
| Qwen3-TTS | Official Qwen repository provides 0.6B and 1.7B models, 10-language support, voice design, custom voices, cloning, and instruction-based control of emotion/prosody. Code and model repository are Apache-2.0. The README recommends an isolated Python 3.12 environment; the current system default is 3.14. | First local TTS candidate. Test 1.7B CustomVoice/VoiceDesign for narrator expressiveness; compare 0.6B if memory or latency requires it. Use only a properly licensed/consented voice reference. |
| Vimoo 1.0 | Official model family supports T2V and I2V; ComfyUI offers matching distilled workflows and a Lite TI2V distilled variant. Official site states a 16 GB VRAM / 32 GB RAM local-preview configuration. Model code and core weights are Apache-2.0. ComfyUI plugin requires ComfyUI 0.34+, Python 3.10+, and PyTorch 2.9.0 + CUDA 13.0. | Leading video candidate for a controlled local test on the 5070 Ti. Not yet commercially cleared end-to-end: Vimoo's third-party notice includes Glyph-SDXL-v2, whose Hugging Face model page does not declare a license. Resolve that component's terms or establish a compliant replacement/omission before commercial use. |
| Wan2.2 TI2V-5B | Official model card states 720p/24 fps and Apache-2.0, but the official single-GPU instructions call for at least 24 GB VRAM with offload options. | Do not assume it will fit a 16 GB GPU. Retain as a comparison candidate only if a reproducible 16 GB configuration is found and tested. |
| HunyuanVideo 1.5 | Official repository states a 14 GB minimum with model offloading. Its community license excludes the EU, UK, and South Korea and imposes additional distribution/disclosure terms. | Not the default for a globally distributed channel because of territorial restrictions. |
| LTX-2.5 | Current ComfyUI-LTXVideo documentation lists 32 GB+ VRAM and 100 GB+ free disk. | Not suitable for the current single 16 GB GPU configuration. |
| FramePack | Official code README advertises low-VRAM generation; however, the linked Hugging Face model page does not expose a model-weight license. | Do not use for commercial production until the weight license is verified. |

### Relevant integration facts

- ComfyUI's official server API accepts validated workflows at `POST /prompt`, exposes a WebSocket at `/ws`, and provides queue/history routes. Use this contract if a dedicated ComfyUI instance is qualified; do not invent a separate queue protocol.
- Qwen3-TTS's package metadata supports Python 3.9+ and pins important dependencies. Keep it in an isolated environment rather than changing the system Python or the existing H3 Studio environment.
- Vimoo's core license does not replace third-party component licenses. Its published notices identify Qwen2.5-VL, Glyph-ByT5, Wan VAE, and SigLIP. Qwen2.5-VL, ByT5, SigLIP, and Wan2.2 model cards show Apache-2.0; Glyph-SDXL-v2 has no license field on its current model page. Treat this as an unresolved commercial-rights blocker, not an implied grant.

## Minimal experiment design

No models were downloaded or installed in this run. Preserve the existing H3 Studio ComfyUI process and all active GPU workloads.

The next isolated experiment, after the component-license issue is resolved, should:

1. Create a separate workspace and virtual environment under the data volume `/mnt/disk1`; do not install large models or caches on the system disk.
2. Use a dedicated ComfyUI process on a separate port and state/output/model directories. Do not modify or attach to the H3 Studio process on port 18766.
3. Generate one 5-second, 720p, 24 fps historical image-to-video shot using the matching Vimoo distilled workflow. Compare the Lite TI2V distilled workflow only if the I2V result or resource use warrants it.
4. Generate one 20–30 second English narration sample using Qwen3-TTS in a separate Python environment. Compare pronunciation, timbre stability, emotion/prosody, latency, and peak VRAM against the eSpeak baseline.
5. Record exact model revisions, dependency lock, GPU peak memory, wall time, output hashes, prompt, source image provenance, and manual quality assessment.
6. Assemble the shot, narration, subtitles, and licensed sound with FFmpeg. Run full decode, audio/video sync, subtitle, and visual review checks.

Acceptance must distinguish technical execution from quality acceptance. A valid MP4 is not a cinematic-quality pass. No public upload or production claim is permitted until historical claims, image/audio rights, model/component licenses, and final editorial quality are checked.

## Decision and unresolved items

- Keep FFmpeg as the deterministic assembly layer.
- Replace eSpeak with a qualified local expressive TTS model for production; Qwen3-TTS is the first candidate.
- Prefer a dedicated Vimoo environment for the first video-model trial, subject to the Glyph-SDXL-v2 licensing blocker.
- Do not use the existing port-18766 ComfyUI music workspace as a video test server.
- Keep all model weights, environments, caches, and generated media on the data volume.
- No model install, production deployment, social upload, or monetization claim was made.

## Market feedback plan

Only after a rights-cleared, quality-approved pilot is ready, publish a small controlled batch (initially 10 original videos) and track actual impressions, viewed-versus-swiped rate, average view duration, retention curve, subscriber conversion, comments, geography, production cost, and monetization eligibility. Do not extrapolate revenue from views or copy another channel's claimed results.

## Sources

- User-supplied X research lead: https://x.com/daodao166888/status/2126647120925192374
- Qwen3-TTS repository and license: https://github.com/QwenLM/Qwen3-TTS ; https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Vimoo model and license: https://github.com/Vimoo-AI/Vimoo-1.0 ; https://huggingface.co/Vimoo-AI/Vimoo-1.0
- Vimoo ComfyUI integration and third-party notices: https://github.com/Vimoo-AI/ComfyUI-Vimoo ; https://github.com/Vimoo-AI/ComfyUI-Vimoo/blob/main/THIRD_PARTY_NOTICES.md
- Glyph-SDXL-v2 model card: https://huggingface.co/nlpcvcode/Glyph-SDXL-v2
- ComfyUI server routes: https://github.com/Comfy-Org/docs/blob/main/development/comfyui-server/comms_routes.mdx
- Wan2.2 TI2V-5B model card: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- HunyuanVideo 1.5 repository and license: https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5
- LTX-Video ComfyUI requirements: https://github.com/Lightricks/ComfyUI-LTXVideo
- FramePack repository and model page: https://github.com/lllyasviel/FramePack ; https://huggingface.co/lllyasviel/FramePackI2V_HY


## License clarification and non-Glyph fallback

A second-pass source check narrowed the Glyph question:

- The official [AIGText/Glyph-ByT5 code repository](https://github.com/AIGText/Glyph-ByT5) includes an Apache-2.0 LICENSE for the code.
- Its README explicitly says (2024-06-28) that weights and code that may have used potentially unauthorized datasets were removed pending the Microsoft Responsible AI process. That statement is a provenance warning, not a blanket license grant for later re-uploads.
- The [nlpcvcode/Glyph-SDXL-v2 Hugging Face model card](https://huggingface.co/nlpcvcode/Glyph-SDXL-v2) has no declared license field. The fact that the upstream code is Apache-2.0 does not establish rights to this particular fine-tuned checkpoint. Keep that checkpoint blocked for commercial use unless the model author/rightsholder provides a clear written license and provenance statement.
- Google's [google/byt5-small model card](https://huggingface.co/google/byt5-small) declares Apache-2.0 for the base model. It is pretrained rather than Glyph-fine-tuned, so it is not a quality-equivalent replacement.

The current ComfyUI-Vimoo source provides a testable fallback hypothesis: `VimooTextEncode` exposes `glyph_conditioning=False`; the tokenizer then omits ByT5 glyph tokens and the encoder supplies zero-valued glyph conditioning/masks. The loader still requires a compatible ByT5 checkpoint. Therefore test the Apache-licensed Google ByT5-small weights as a compatibility-only loader input, set glyph conditioning off for both prompts, and prohibit generated in-frame text. Add titles/subtitles in FFmpeg instead. This is **not yet validated**: first verify checkpoint key/shape compatibility and run a fixed-seed quality comparison; do not call it a production-approved workaround until both pass.

## Updated local resource gate

A read-only Z890 check on 2026-11-29 found:

- RTX 5070 Ti: 16,303 MiB total; 11,347 MiB free in the sampled idle window (the 18766 H3 Studio ComfyUI process remains active and must not be reconfigured).
- System memory: 91 GiB total, 43 GiB available; swap 13 GiB used of 15 GiB.
- Python 3.10.18 exists but has no Torch. The H3 Studio environment is Python 3.13.5 / Torch 2.10.0+cu128 / Transformers 5.8.1 / Accelerate 1.14.0. Do not modify this environment.
- The Qwen3-TTS README recommends a fresh Python 3.12 environment; its package metadata lists Python 3.9+ and classifiers through 3.13. Any compatibility test must use a new environment under `/mnt/disk1`, with caches also redirected there.

The 11.3 GiB free-VRAM snapshot is below the approximately 13.6 GiB peak reported in Vimoo's technical report for the 720p/121-frame offloaded pipeline. Do not start the full 720p job while this GPU occupancy remains. Start with a dedicated process, batch 1, the official 16 GB flags, and a smaller 832x480 pilot only after a new resource snapshot confirms sufficient headroom. The H3 Studio process on port 18766 remains untouched.

## Additional official sources

- Glyph code license and provenance notice: https://github.com/AIGText/Glyph-ByT5/blob/main/LICENSE ; https://github.com/AIGText/Glyph-ByT5/blob/main/README.md
- Glyph-SDXL-v2 model card: https://huggingface.co/nlpcvcode/Glyph-SDXL-v2
- Google ByT5-small model card and Apache-2.0 declaration: https://huggingface.co/google/byt5-small
- Qwen3-TTS 0.6B CustomVoice model card and Apache-2.0 declaration: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Vimoo 1.0 technical report and GPU memory results: https://vimoo.ai/research
- Vimoo official 16 GB ComfyUI memory guidance: https://github.com/Vimoo-AI/ComfyUI-Vimoo/blob/main/docs/performance.md


## 2026-11-29 follow-up: local TTS comparison and non-Glyph checkpoint compatibility

### Qwen3-TTS: two real Z890 GPU generations

An isolated project environment and model cache were created under `/mnt/disk1/ai-rnd/qwen3-tts`; the H3 Studio environment and its running ComfyUI service were not modified. The environment is a Python 3.13.5 venv overlay with `--system-site-packages`, inheriting the existing Torch/Torchaudio runtime read-only and installing Qwen-specific packages into the new venv:

- `qwen-tts==0.1.1`, `transformers==4.57.3`, `accelerate==1.12.0`, `sox==1.5.0`.
- Inherited Torch/Torchaudio: `2.10.0+cu128`; RTX 5070 Ti, compute capability (12,0). No FlashAttention was installed; both tests used PyTorch SDPA. Gradio was intentionally omitted because the API inference path does not need the demo UI.
- Both official model cards declare Apache-2.0. Model revisions are pinned below.

The same 40-word Broad Street narration was generated twice:

| Measurement | 0.6B CustomVoice / Aiden | 1.7B VoiceDesign |
|---|---:|---:|
| Model revision | `85e237c12c027371202489a0ec509ded67b5e4b5` | `5ecdb67327fd37bb2e042aab12ff7391903235d3` |
| Load time | 13.139 s | 20.608 s |
| Generation time | 28.164 s | 25.734 s |
| Output duration | 12.72 s | 15.28 s |
| Real-time factor (generation / audio duration) | 2.214 | 1.684 |
| Peak allocated VRAM | 2,440.6 MiB | 4,445.1 MiB |
| Peak reserved VRAM | 2,646.0 MiB | 4,778.0 MiB |
| Output format | 24 kHz, mono, PCM16 WAV | 24 kHz, mono, PCM16 WAV |
| Output SHA-256 | `84aa884f7b2560da9ba585b741f1788cf23e9aa0043219bb1358f5307ad44d2d` | `eadb481816178d513f0d6f3ec7a46452ca4f6b7e828c4b169bc8239450ce3f49` |

Both files passed FFmpeg decode and volume inspection. Aiden sample: mean `-23.1 dB`, max `-3.4 dB`; VoiceDesign sample: mean `-23.8 dB`, max `-3.3 dB`. Silence detection found several 0.27–0.69 second pauses in the VoiceDesign sample, consistent with its deliberately measured pacing. These objective checks do not prove pronunciation, naturalness or emotional fit. Human listening and editorial acceptance remain open.

Local listening page: `/mnt/disk1/ai-rnd/qwen3-tts/output/compare.html`. Audio and JSON receipts are in the same output directory. Model files and caches remain on the data volume.

### Vimoo: Apache-licensed ByT5 base checkpoint compatibility test

The fallback hypothesis is now stronger than source inspection alone:

1. The official Google `google/byt5-small` model card declares Apache-2.0. Its base checkpoint has `shared.weight` shape `384 × 1472`; it is not Glyph-finetuned.
2. The current ComfyUI Vimoo config expects vocabulary size 1510 and hidden size 1472. A compatibility-only checkpoint was constructed by retaining the Google base encoder tensors and zero-padding the shared embedding from 384 to 1510 rows. No Glyph-SDXL-v2 checkpoint or its uncertain training data was used.
3. The derived file `vimoo-byt5-base-no-glyph.safetensors` is 877,273,296 bytes, SHA-256 `78132ec987c579c137a7df4463ae1facac95c66faeb52b1fa0505e83b4c60b88`.
4. CPU-only ComfyUI `ByT5SmallModel.load_sd` returned **All keys matched successfully**, with 0 missing keys, 0 unexpected keys and loaded shared shape `1510 × 1472`.
5. Official `VimooTextEncode` exposes `glyph_conditioning=False`; source inspection shows that this omits ByT5 glyph tokens and emits zero glyph conditioning/masks. Use this option for both prompts and add all titles/subtitles in FFmpeg. Do not use this base checkpoint with glyph conditioning enabled.

**Acceptance boundary:** this proves base-checkpoint shape/load compatibility in the ComfyUI core only. It does not yet prove the complete Vimoo loader, Qwen+Vimoo text-conditioning graph, video sampler, output quality or production suitability. The next minimal test must use a dedicated ComfyUI-Vimoo environment and the supplied I2V Distilled workflow, with glyph conditioning off and no in-frame text.

### Dedicated Vimoo environment requirement

A read-only check of the existing H3 Studio ComfyUI found:

- ComfyUI revision `3aba3daef37af4692c86cf5b2122b488ab941325`, version string `v0.33.0-27-g3aba3dae`.
- Torch `2.10.0+cu128`; the official Vimoo ComfyUI quick start specifies ComfyUI 0.34.0+ and Torch 2.9.0 + CUDA 13.0. The existing H3 checkout also contains untracked user files. Do not upgrade, clean, modify or reuse it as the video runtime.
- Therefore the next integration test requires a separate ComfyUI checkout and environment under `/mnt/disk1/ai-rnd/vimoo`, pinned to the official plugin requirements. No such environment or plugin installation has been claimed complete yet.

At the latest resource snapshot, RTX 5070 Ti had 11,976 MiB free while the H3 Studio ComfyUI process remained active. Vimoo's technical report states approximately 13.6 GB peak for its offloaded 720p/121-frame pipeline. Do not start that full job with the current free-memory headroom. Wait for a permitted GPU window or qualify a smaller resolution under the official 16 GB launch/offload settings; never kill or reconfigure the H3 process to free VRAM.

## Updated decision

- **TTS:** keep both Qwen variants. Use 1.7B VoiceDesign as the first human-listening candidate (lower measured RTF and more controllable narrator design); retain 0.6B CustomVoice as the lower-VRAM fallback. This is a candidate ranking, not a subjective quality pass.
- **Video:** retain Vimoo as the first candidate, but use the tested Apache-licensed base ByT5 checkpoint only with glyph conditioning disabled. Keep the original Glyph-SDXL-v2 fine-tuned weights blocked pending explicit weight-license and provenance evidence.
- **Engineering:** the existing H3 Studio environment remains untouched. Build a dedicated Vimoo ComfyUI runtime on the data disk, then run the smallest I2V Distilled end-to-end sample when the GPU has adequate headroom.
