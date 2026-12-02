# Media acquisition acceptance and bounded publisher delivery
Date: 2026-12-02. Source: star8592/ZoriaDownloader R24-R27.
Applicability: authorized public media delivery and local file export, not arbitrary platform extraction.

## Reusable verified pattern
A resource catalog is not download success. Separate discovery, transfer, publication, decode and actual product acceptance. For a documented publisher catalog with explicit license, validate selected metadata before acquisition; constrain normal HTTPS CDN redirects to the publisher domain and expected object identity; reject access denials; stream to a private staging file; compare publisher length/hash and independent local SHA-256; publish without overwriting; decode in an independent media tool. SHA-1 from metadata is a compatibility integrity check, not authenticity proof. No credential, private URL or media bytes are shared.

Evidence: [R24 implementation and real public OGV result](https://github.com/star8592/ZoriaDownloader/blob/99664949ce39f942ef958de8bb68f5a8e170c51a/docs/R24.md); [R25 actual Tk callbacks under Xvfb](https://github.com/star8592/ZoriaDownloader/blob/793ce2c18016f60408e13267428efe83bb999906/docs/R25.md). Live open-license film: 69,900,656 bytes, publisher SHA-1 matched, SHA-256 a4079b4373ad040e63390cd364f78ad1d69a821bc917b6484d10b66598b83933, full FFmpeg decode passed. Reproducer: tools/e2e_r25_archive.py at R25 (network-dependent, needs FFmpeg, Xvfb, Python/Tk, Rust dependencies). No measured WAN superiority claim.

## Negative results and adoption boundaries
[R21](https://github.com/star8592/ZoriaDownloader/blob/879aef75d8f14860f055a1867a292b5f81486f61/docs/R21-P0.md): GitHub Actions job did not start because budget prevented use. Native Windows minimal EXE passed, full build did not. Do not infer build failure from missing CI startup, or bypass an approved-workspace denial.
[R23](https://github.com/star8592/ZoriaDownloader/blob/1d7c21e41cd29f1a90898b02bbc6c89d8aa70a15/docs/R23.md): Chrome sandbox helper configuration aborted isolated browser; Firefox lacked expected receipt. Do not disable sandbox or alter a live profile to manufacture a pass.
[R27](https://github.com/star8592/ZoriaDownloader/blob/4907ce0fa654190a4b68b57b72fea989d07f13a4/docs/R27.md): owner export and API prototypes are offline-tested, not live social-media downloads. Direct share-link acceptance remains 0/5. Reprioritize experiments by actual customer outcome, not code counts.

Reuse recommendation: media pipelines and evidence-based delivery projects may adopt the staged integrity/publish pattern and distinct acceptance labels; evaluate filesystem hard-link support, license compatibility, resource limits and crash behavior. This is a shared design lesson, not a claim of adoption in other projects or production release.
