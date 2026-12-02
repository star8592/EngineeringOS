# Research-first engineering workflow adoption register

Updated: 2026-11-29  
Canonical standard: [RESEARCH_FIRST_ENGINEERING_WORKFLOW.md](RESEARCH_FIRST_ENGINEERING_WORKFLOW.md)

## Purpose

Track which active project agent entrypoints reference the canonical EngineeringOS seven-step workflow. This is an adoption record, **not** a claim that every task or release has already been audited for compliance. Future architecture, performance, reliability and feature work must still leave issue/PR-level evidence and actual test receipts.

## Initial adoption pass

| Project | Entry point | Change record | State |
|---|---|---|---|
| EngineeringOS | [AGENTS.md](../../AGENTS.md) | Canonical source | On main |
| Zoria Control | [AGENTS.md](https://github.com/star8592/Zoria-Control/blob/main/AGENTS.md) | [PR #202](https://github.com/star8592/Zoria-Control/pull/202) | Merged |
| DevControl Next | [AGENTS.md](https://github.com/star8592/DevControl-Next/blob/main/AGENTS.md) | Direct one-line canonical-link update on main, respecting its single-mainline/no-task-branch contract | On main |
| GlobalGameFoundry | [AGENTS.md](https://github.com/star8592/GlobalGameFoundry/blob/main/AGENTS.md) | [PR #623](https://github.com/star8592/GlobalGameFoundry/pull/623) | Merged |
| ProductSignalLab | [AGENTS.md](https://github.com/star8592/ProductSignalLab/blob/main/AGENTS.md) | [PR #143](https://github.com/star8592/ProductSignalLab/pull/143) | Merged |
| CryptoOpportunityLab | [AGENTS.md](https://github.com/star8592/CryptoOpportunityLab/blob/main/AGENTS.md) | [PR #9](https://github.com/star8592/CryptoOpportunityLab/pull/9) | Merged |
| Web3ReasonLab | [AGENTS.md](https://github.com/star8592/Web3ReasonLab/blob/main/AGENTS.md) | [PR #4](https://github.com/star8592/Web3ReasonLab/pull/4) | Merged |
| video-reverse-engine | [AGENTS.md](https://github.com/star8592/video-reverse-engine/blob/auto/stonkfly-20260911-134336-stonkfly/AGENTS.md) | [PR #2](https://github.com/star8592/video-reverse-engine/pull/2) | Merged |
| video-factory-v2 | [AGENTS.md](https://github.com/star8592/video-factory-v2/blob/master/AGENTS.md) | [PR #4](https://github.com/star8592/video-factory-v2/pull/4) | Merged |
| DevControl China | [AGENTS.md](https://github.com/star8592/DevControl-China/blob/main/AGENTS.md) | [PR #5](https://github.com/star8592/DevControl-China/pull/5) | Merged |
| amath-socthink-skill | [AGENTS.md](https://github.com/star8592/amath-socthink-skill/blob/main/AGENTS.md) | [PR #1](https://github.com/star8592/amath-socthink-skill/pull/1) | Merged |
| engineering-chronicle | [AGENTS.md](https://github.com/star8592/engineering-chronicle/blob/main/AGENTS.md) | [PR #4](https://github.com/star8592/engineering-chronicle/pull/4) | Merged |

| ZoriaDownloader | [AGENTS.md](https://github.com/star8592/ZoriaDownloader/blob/50fdbc15a2a912945e1bc1a267fdccd0f91af53e/AGENTS.md) | [PR #1](https://github.com/star8592/ZoriaDownloader/pull/1) | Pushed development branch; PR open |

## Adoption boundaries

- Each project retains its own security, data-isolation, release, rollback, authorization and product-quality contracts.
- Cross-project reuse means sharing source references, reproducible tests, adapters, lessons and versioned findings; it does not mean sharing credentials, private customer data, production databases or mutable runtime state.
- A project entrypoint link is only the first adoption step. Actual compliance is evidenced by the next real issue/PR/experiment, not by the existence of this register.
- This first pass covered the active repositories listed above. It is not an exhaustive audit of every repository in the account; dormant/legacy repositories and repos without an identified engineering entrypoint remain outside scope.

## Shared experiment proving the loop

[EXP-053 — Historical short-form video pipeline feasibility](../experiments/EXP-053-history-shortform-video-pipeline.md) records external model/license research, actual Z890 TTS generations, a no-Glyph ByT5 compatibility experiment, isolated ComfyUI tests, a public-domain asset and the current GPU blocker. It distinguishes verified results from pending end-to-end video generation and human quality acceptance.
