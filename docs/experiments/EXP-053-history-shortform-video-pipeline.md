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


## 2026-11-29 follow-up: isolated ComfyUI-Vimoo runtime and workflow qualification

### Separate runtime created without touching H3 Studio

A dedicated runtime was prepared on the Z890 data volume:

- ComfyUI v0.38.0, commit `6b747c0428c343e1417219641db93a4fb7cb69ae`.
- ComfyUI-Vimoo commit `b6a0fbc6215a726a63447e4fc31c7ce75306d3cd`.
- Python 3.13.5; Torch `2.9.0+cu130`; CUDA 13.0; torchvision `0.24.0+cu130`; torchaudio `2.9.0+cu130`; Transformers `4.57.3`.
- Hardware recognized as RTX 5070 Ti, compute capability (12,0).
- All environment, model cache, model files, inputs, outputs, temp and user state are under `/mnt/disk1/ai-rnd/vimoo` and `/mnt/disk1/.cache`. The existing H3 Studio ComfyUI checkout at port 18766 (v0.33.0-27-g3aba3dae, Torch 2.10.0+cu128) was not upgraded, cleaned, reused or modified.

### Actual upstream tests

Tests were run with `CUDA_VISIBLE_DEVICES=""` so they did not consume GPU memory:

- Ruff check: PASS.
- Ruff format check: PASS (39 files already formatted).
- ComfyUI-Vimoo CPU unit suite: 308 tests, 6 skipped, 0 failures.
- Frontend Node tests: 8 passed, 0 failures (Node 22.22.1).
- `pip check`: no broken requirements.

The suite emitted warnings about intentionally uninitialized fake model operations in CPU fixtures; the test result was still OK. No real Vimoo checkpoint was loaded during these tests.

### Public-domain historical reference and custom no-Glyph workflow

A reference asset was downloaded from Wellcome Collection:

- Work: “A map taken from a report by Dr. John Snow”, identifier L0072917, from the 1855 report on the 1854 Soho cholera outbreak.
- Rights: Public Domain Mark; Wellcome states the work may be used for any purpose without restriction under copyright law.
- Original: 4757 × 4418 JPEG, 2,696,565 bytes, SHA-256 `3a3ac6602690f51fef618a8c1c6f5f69c5efe2b29eaf9bc1caf3439c06205aa2`.
- Derived input: centered 9:16 crop, 720 × 1280, saved as `broad-street-map-portrait.jpg` in the isolated ComfyUI input directory. Provenance and credit are recorded in `assets/ASSET_PROVENANCE.md`.

A copy of the official I2V Distilled workflow was created at `workflows/broad_street_i2v_distilled_no_glyph.json` (SHA-256 `4b7f41a3df033f29529b8b120b55f592785537662a0b7e869cdbc3c0ba34eaec`). It:

- Uses the Wellcome map as its first frame.
- Uses 720 × 1280 portrait output, 49 frames at 24 fps (about 2.04 seconds) for the first low-cost technical sample.
- Sets `glyph_conditioning=False`.
- Points the required ByT5 loader filename to the previously load-tested Apache-licensed Google ByT5-small zero-padded compatibility checkpoint.
- Enables tiled VAE decoding and keeps the official I2V Distilled model, LoRA, scheduler and sampler defaults.
- Requests a slow controlled push-in and lateral drift while preserving the historical map; new lettering, labels, captions and logos are prohibited. Final titles/subtitles are reserved for FFmpeg.

The custom workflow passed the plugin's graph-integrity checker; its image path and ByT5 symlink resolve correctly. This is workflow preparation and CPU graph validation, not a generated video.

### Model download and GPU resource boundary

The official Vimoo-AI ComfyUI model repository revision `41c2c4e914981a835dc0ba19c1f388d82d8b7456` was selected. The seven required I2V Distilled files total 42,355,577,043 bytes (39.45 GiB): I2V diffusion model, Qwen2.5-VL text encoder, distilled LoRA, SigLIP vision encoder, Wan VAE and their metadata. The original Glyph-SDXL-v2 checkpoint is not included. A resumable background download is running with a lock and log under `/mnt/disk1/ai-rnd/vimoo/logs`; completion has not yet been claimed.

A dedicated launcher binds only to `127.0.0.1:18770`, routes input/output/temp/user directories to the data volume and uses the official 16 GB settings: dynamic VRAM, async offload 2, reserve VRAM 3, cache RAM 6–8. It refuses duplicate launch and never kills another process. Its preflight requires at least 14,000 MiB free VRAM and 32 GiB available RAM.

The preflight was actually run on 2026-11-29 and correctly refused launch: only 11,978 MiB VRAM was free, below the 14,000 MiB threshold. The H3 Studio ComfyUI process on port 18766 remains untouched. Other currently online devices expose no second suitable NVIDIA GPU: XPS15 reports GTX 1650 4 GiB; the Windows desktop reports Intel Arc; other checked nodes did not expose an NVIDIA GPU. Do not kill or unload the H3 process or weaken the memory threshold to force a run.

### Current acceptance state

- **PASS:** isolated ComfyUI/plugin installation, dependency consistency, lint/format, CPU unit tests, frontend tests, ByT5 base checkpoint compatibility, custom workflow graph integrity, asset provenance.
- **IN PROGRESS:** download of the pinned I2V Distilled weights.
- **BLOCKED BY RESOURCE HEADROOM:** actual GPU inference; current free VRAM is below the safe threshold.
- **NOT YET TESTED:** end-to-end Vimoo text encoder load with the fallback checkpoint, I2V sampling, motion quality, temporal consistency, final MP4 decode, and human visual acceptance.

Do not describe the pipeline as video-generation-ready or production-ready until the end-to-end sample is generated, decoded and visually reviewed.


## 2026-11-29 follow-up: reuse existing H3 assets and archival fallback

The owner suggested using the installed MiniMax H3.1 video model. Local inspection confirms extensive MiniMax-H3 FL2VA/Ref2VA assets, pruned ConvRot INT8 checkpoints, Turbo LoRAs, both VAEs, and existing H3 mode routing. An independently named H3.1 checkpoint was not identified in the inspected directories; do not assume the exact version. The H3 router's legacy submission scripts target port 8188, which did not respond; the running 18766 instance is a music-only configuration and was not repurposed. Existing H3 output evidence includes a real 448x672, 56-frame, 24 fps I2V clip from 2026-11-23 (SHA-256 9fc9ef045c9ac31eb53e59b6cd61c59eb1c294d8f18e20c1062af56aed619a60). Its historical receipt explicitly leaves visual acceptance open. A later 2026-11-24 run failed when nvidia-smi returned nonzero and the H3 server exited; a PCIe/Xid79 diagnostic exists. The prior H3 preflight recorded a 12,288 MiB minimum free VRAM. Current snapshots were approximately 9,348–10,012 MiB; do not override the prior gate or stop other jobs. No new H3 generation was submitted.

The [official H3 license](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE), sections I and V.4, explicitly excludes the US, EU, UK and Republic of Korea and extends territorial restrictions to outputs. Until the exact checkpoint and applicable license/permission are established, H3 is not cleared for global distribution. The official H3 repository and integrations list describe H3, not proof of an installed H3.1 checkpoint. A locally installed model is not proof of commercial rights.

Vimoo download log now reports completion at 08:31:49 on 2026-11-29. All five selected safetensors files matched the pinned expected byte sizes; header JSON parsed and maximum tensor offset matched payload length. This is a structural check, not full SHA-256 authentication of every checkpoint or live inference. Full video generation remains blocked by GPU headroom and end-to-end qualification.

### Actual new archival preview

Created a CPU-only deterministic archival camera move with original Wellcome map and existing Qwen3-TTS 1.7B narration, rather than allowing a generative model to alter historical evidence. No H3/Vimoo-generated footage is present. Output: `/mnt/disk1/ai-rnd/history-production/output/broad-street-archive-preview.mp4`; H.264/AAC, 720x1280, 24 fps, 15.291667 s, 1,673,248 bytes. SHA-256: `0bb51d566ecea692a87a4843188e50db96e5cca5d5f878bbc79db23e4e6fab7b`. Full FFmpeg decode passed. Manual editorial review remains pending. Build script and receipt are stored locally under the same workspace. No publication took place.

A read-only routing prototype `scripts/engine_plan.py` distinguishes archival evidence (FFmpeg), narration (Qwen), and generated reenactments (candidate engines subject to rights, resource and end-to-end qualification). Seven unit tests passed; live routing correctly returned FFmpeg ready for archival work and Vimoo blocked for global reenactment. The planner does not launch or stop any process. Preserve archival maps, charts and quotations with deterministic rendering; mark synthetic reenactments separately and use a rights-cleared engine. Continue with exact checkpoint identification, safe GPU window, real generated shot and visual review, rather than treating existing assets or unit tests as a production release.


## 2026-11-29 follow-up: source-led production and full narration timeline

Recovered four complete core English and Chinese prompt modules from the original creator thread, preserving them locally for internal research, separate from independent adaptations. [Root](https://x.com/daodao166888/status/2126647120925192374), [English modules 1–3](https://x.com/daodao166888/status/2126647692290118039). Visible additional replies were reviewed; hidden and nested reply coverage remains incomplete. No full third-party prompt text is reproduced here. The transferable method is evidence-backed counterintuitive topic selection, continuity-controlled character design, structured narrative beats, and shot-level camera/action/audio planning. The author confirmed in a visible reply that actual video models are needed; static diagrams are not equivalent to cinematic motion.

The pilot uses a brewery exception in the 1854 London cholera outbreak as its hook, rather than the familiar pump-handle hero narrative. [CDC](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section2.html), [Snow's 1855 text via UCLA](https://epi-snow.ph.ucla.edu/Stream2_BSPoutbreak_a.html), [historical analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7150208/). It explicitly notes that the epidemic was declining before handle removal and does not claim beer is a medical preventive measure. Eight claims with source IDs and six narrative beats were saved in episode.json.

Actual Qwen3-TTS 1.7B VoiceDesign single-pass generation: model revision `5ecdb67327fd37bb2e042aab12ff7391903235d3`, 24 kHz mono PCM16, 72.88 s, model load 38.31 s, generation 66.385 s, peak CUDA reserved 5730 MiB; WAV SHA-256 `832ef173fed43608a446837de249683b40ebcab9535f03926eef844ecffed488`. CPU whisper.cpp base.en q5_1 returned 25 timestamped segments and normalized word-sequence match ratio 0.9801 against the script; this is ASR agreement, not a human voice-quality rating or forced alignment. Grouped into 15 contiguous shots with valid claim references and 23 readable-duration caption segments. Five shots have candidate reconstruction prompts but were not submitted. Original 90-second planning template was retimed to observed narration duration.

Actual MP4: `broad-street-brewery-preview.mp4`, 720x1280 H.264/AAC, 24 fps, 72.88 s, 2,583,965 bytes, SHA-256 `a997e9804ef2163e61f3b609b351f89ce74c939a11ab67623230aba4a2af1f99`. FFmpeg full decode and timeline/claim-reference checks passed. Video is a narration/editorial research preview using original schematic cards and a public-domain archive map, **not** H3/Vimoo cinematic footage. Manual viewing/listening, visual shot generation, finer caption quality and publication review remain pending. Post-TTS free VRAM 9533 MiB, below existing heavy-video preflight limits; no other processes were stopped. No publication or performance claims.

Production policy: [YouTube originality](https://support.google.com/youtube/answer/1311392), [ad suitability](https://support.google.com/youtube/answer/6162278), [AI disclosure](https://support.google.com/youtube/answer/14328491). Do not equate AI use with automatic monetization denial or approval. Require independent episode research and editorial value, preserve source artifacts, avoid graphic sensationalism, disclose applicable realistic generated footage, and track rights. Reuse production infrastructure, not a mass-produced interchangeable video template. Next experiment: replace only rights-cleared reconstruction candidates with actual image/video model outputs, preserve the archival path, and compare human-reviewed narrative and cinematic quality.


## 2026-11-29 follow-up: low-VRAM real generation, director contract and licensing

Director v0.4: two reconstructed character definitions (not sourced likenesses), three environments, eleven independent reconstruction candidates mapped to the fifteen existing voice-aligned shots; character/reference IDs, period constraints, single action, motivated camera movement, and image/motion prompts. Actual reference images and human approval remain pending. Local review HTML references the real 72.88s preview, fifteen frames, subtitles, character and shot manifests; static validation found nineteen existing referenced files and fifteen ordered seek buttons. No browser-rendered acceptance claimed.

Found existing LTX-Video 2B v0.9 and T5XXL FP8 checkpoints. Important licensing conflict: local safetensors header reports Apache 2.0, but the [official exact-version RAIL-M license](https://huggingface.co/Lightricks/LTX-Video/blob/1947aa41fdbe8ba201549d86e0763d6c932367c3/ltx-video-2b-v0.9.license.txt) limits use to academic/research purposes. Treat the experiment as isolated non-commercial research, do not integrate its frames into the commercial episode, and do not infer model rights from code or metadata. Isolated ComfyUI core revision 6b747c0, disabled custom nodes, CPU T5 and VAE, low-VRAM mode, 5GB reserve. 320x576, 33 frames, seed 1854, Euler 16 steps, CFG 3.0. Inference log: 16-step sampling ~17s, prompt executed in 211.95s. Monitor timed out after 256.7s including startup; did not record successful history API response. Recovered all 33 PNGs from isolated output: metadata equals submitted graph, all 33 decoded frames unique, mean adjacent pixel absolute difference 2.108/255. Encoded H.264 24fps 1.375s research-only MP4; full decode and frame-count verification passed, SHA-256 `27ebf273380b83b93e26d788e7f24ef71bc7e6dddd7eee52c9ae43b74c1985f8`. Human visual/motion quality acceptance remains pending. Isolated port confirmed closed after experiment. First launcher failed on shell brace expansion; corrected explicit directories. No unrelated services stopped. Need separate bounded startup and inference timers plus final artifact/history recovery rather than duplicate submission.

Corrected Vimoo fallback provenance: only the previously created compatibility symlink was renamed to `vimoo_byt5_base_no_glyph.safetensors`; private workflow selects the explicit fallback and has Glyph disabled. Verified loader filename, target and disabled flag; workflow SHA-256 `8d3df890b6f6a8fb037a8bb438e296ac9f863086deffca29335385e3e0882253`. The first validation used the wrong widget index; corrected check passed. No full Vimoo inference or quality claim.

For a potentially commercially usable lightweight fallback, selected [Wan2.1 T2V 1.3B](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B) (Apache-2.0 model card; upstream reports 8.19GB VRAM in its specified setup, not measured locally). Pinned Comfy-Org/Wan_2.1_ComfyUI_repackaged revision d6258323e18f14c60d37899da97ca555f3118259, BF16 1.3B denoiser, scaled FP8 UMT5 encoder, Wan2.1 VAE; 9,827,826,743 bytes total. Created isolated download with lock and expected per-file SHA-256 from LFS metadata; process launched, completion unverified at this point. No new commercial inference. This is a targeted backup because H3 global-use authorization/version remains unresolved and Vimoo has not passed live inference under available resources; do not download unrelated models or equate model availability with production readiness.
