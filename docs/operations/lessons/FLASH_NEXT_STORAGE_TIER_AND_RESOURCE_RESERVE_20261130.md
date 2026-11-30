# Flash-Next on a workstation: readiness is not inference throughput
2026-11-30 · bounded local synthetic experiment.

An existing 83.6GB Qwen3.8-Flash-Next IQ3_S two-shard model and installed Strata CUDA engine 0.1.48 were reused. A private loopback profile used 4096-token context, one slot, 8 CPU workers, vision and MTP off, mapped experts, and a 3072MiB VRAM reserve. An initial spec=1 configuration was rejected by the native IQ pack, which requires spec >=2; restoring the previously qualified spec=4 let the server reach readiness.

A synthetic report request with 164 prompt tokens did not return a report within the 110-second HTTP request budget. This is not evidence of poor report quality or a measured generation rate. During the mapped run the engine reported 41.9GiB in the file tier and a rotational drive at approximately 0.15GB/s in its prefill plan. The model path was on a mechanical data disk despite a symlink under a former SSD path. Cold storage reads are a plausible bottleneck; a controlled resident-vs-mapped or SSD comparison is still required.

Sampled free VRAM remained at least 2550MiB and available RAM at least 72345MiB during the run. A conservative resource watchdog retained the engine's own memory protection. The request timeout led to termination of the owned experiment process group; a separate subsequent check found no experiment listener or process and GPU use returned to approximately 2.8GiB. No unrelated process or shared model configuration was modified.

Operational lesson: verify the resolved physical storage mount, mapped expert working set, GPU reserve and actual request completion before selecting a large-model route. Keep production quality qualification separate from startup readiness. Do not move large files blindly onto a nearly full SSD or silently replace a requested high-quality model with a smaller one. Test resident placement with measured headroom and compare warm/cold request costs. No production claim or private classroom data.

Sources: https://github.com/Niko1221/Strata/blob/main/docs/DETAILS.md ; https://github.com/Niko1221/Strata/blob/main/docs/MODELS.md . Check the installed engine version before applying upstream flags.
