# WebGL GPU timing and resource lifecycle — reusable engineering evidence

Date: 2026-11-28. Origin: DanDao V54.1 / V55.1. Scope: WebGL2 applications and optional Three.js visual effects; not a claim of adoption in another project.

## Problem and proven technique
CPU submission time is not actual GPU time. Optional effect benchmarks must expose incomplete GPU query groups rather than silently treating missing samples as zero. Use EXT_disjoint_timer_query_webgl2 asynchronously, bound outstanding queries, poll results, record disjoints/skipped/pending, and dispose query objects on exit. Reject incomplete groups from fixed-sample comparisons. Compare alternating or ABBA on/off groups with equal warm-up and workload. Report P50/P95 and variation between repeated baselines, not just average FPS. Where the extension is unavailable, state that hardware timing is unavailable; never substitute CPU timings under a GPU label.

Optional asynchronous cubemap probes need resource ownership across view changes: invalidate stale requests, release render targets after readback when disabled or outside the applicable interior, and cache bounded CPU-side spherical harmonic coefficients separately from GPU allocations. Validate repeated switches and restoration of baseline state. An optional global diffuse probe is not spatial GI.

## Verified origin evidence
- V55.1 immutable source: https://github.com/star8592/DanDao/commit/cfd2fa641235d2e9ac8f5de7eec4f16f4de8a038
- Reproduction script, raw JSON and screenshots: https://github.com/star8592/DanDao/tree/cfd2fa641235d2e9ac8f5de7eec4f16f4de8a038/docs/qa/world-light-v55
- GPU timer and four tests: https://github.com/star8592/DanDao/tree/cfd2fa641235d2e9ac8f5de7eec4f16f4de8a038/tools/visual-world-lab/world-light
- RTX 5070 Ti desktop Chrome WebGL2, two viewport sizes, 16 groups × 36 samples = 576 valid GPU queries, zero disjoint/skipped/pending; 38 browser cases, 4 targeted unit tests, two incremental builds.
- Forest shafts exhibited measurable cost; repeated baselines varied. Reflection blend remains experimental. Cave first-reveal rolling maxima 372.322 ms and 221.633 ms are not isolated causal measurements; investigate first-use shader/material/texture costs before claiming a cause.

## Upstream references and reuse constraints
Khronos extension specification: https://registry.khronos.org/webgl/extensions/EXT_disjoint_timer_query_webgl2/
Three.js LightProbe documentation: https://threejs.org/docs/pages/LightProbe.html
Check the receiving project's renderer/library versions, extension support, hardware and applicable source license before integration. Preserve attribution. Do not infer mobile GPU results from a portrait desktop viewport; do not infer sustained FPS or production acceptance from fixed queries. Existing game production was unchanged; no other project has been verified to adopt this technique yet.

Follow the [canonical seven-step workflow](../RESEARCH_FIRST_ENGINEERING_WORKFLOW.md). Reuse the measurement pattern before building another timer; repeat with actual receiving workload and preserve rollback capability. Record adoption separately from this shared reference.

## V56 follow-up: separate procedural generation from first GPU use
DanDao V56 evidence: https://github.com/star8592/DanDao/tree/65eb142bd62648caa6d3b210a5819cbd93d4cb87/docs/qa/world-light-v56 . Reset the rolling GPU timer at the exact reveal action, record CPU durations of the object-creation functions separately, and compare first vs repeated reveals. On desktop RTX 5070 Ti, first openLid 65.5ms + presentReward 117.8ms; first GPU rolling maximum 266.757ms vs repeat 28.969ms. Repeated CPU generation still costs 51.1ms + 125.1ms. This is not proof of shader compilation as root cause or end-to-end latency. Use measured A/B of async shader compilation, texture upload and deterministic procedural generation independently; avoid disguising work by moving stalls into another frame. V56 also verifies release of temporary cubemap targets after readback while retaining the bounded CPU SH cache. 28 browser cases, 288 complete fixed mountain queries, 4 builds and 5 targeted unit tests; isolated fixtures, no production deployment or cross-project adoption yet.
