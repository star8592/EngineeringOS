# Shared Rapid Delivery Architecture — v1
Owner decision 2026-11-28 · EngineeringOS shared standard for DevControl Next and Zoria Control. This document defines common contracts and proven lessons, not a claim of joint production deployment.

## 1. 双机、双引擎、双版本
- Z890 and XPS15 each retain independently enrolled Next and Zoria Agents. Each product keeps its own OAuth, keys, device IDs, data, ports, service names and release authority. Never share credentials or bypass explicit denials. Both hosts retain independently verified current and last-known-good immutable Agent releases. Maintain cross-host build/recovery capability; loss of a physical host is not solved by two processes on it.
- Upgrade one engine on one host at a time, preserve another authorized control path, drain accepted work and durable completions, preserve enrollment and data, arm an independent local rollback watchdog BEFORE activation, switch the release pointer, verify exact executable identity and authenticated readiness plus an actual product task, then confirm or roll back. A disconnected controller cannot cancel the local rollback protection. Do not restart user Chrome or share a HumanAttached CDP lease.
- Next is the commercial execution path and Zoria is an independent rescue path when authorized. In Zoria's own workflow the roles may reverse after checking actual authorization. A tool permission denial is not a transport failure.

## 2. 六层架构
| Layer | Contract |
|---|---|
| Scheduler | Independent jobs in parallel; one mutation per canonical target; persistent original task ID, attempt, source SHA and real receipts; ambiguous send requires reconciliation, not replay. |
| Control | Independently authorized engines; separate transport reachability, heartbeat, execution readiness and task scope. |
| Development | One canonical main per product; bounded interfaces and independently versioned components; no forced merge of product repositories. |
| Build | Git-diff + resolved dependency graph selects affected deliverables; immutable SHA, content hashes and toolchain/target/features/cache identity; build once, reuse verified binaries; shared caches only when safe and compatible. |
| Release | One command plan/apply/status/rollback; explicit actual authorization; stage on data disks; short writer lock; current/previous pointers; independent host watchdog; bounded health and rollback verification. Auth/Web and schema changes maintain compatibility. |
| Feedback | Actual process/version and signed end-to-end task results; pending/uncertain/forbidden distinct; evidence retained, periodic deeper CI and incident regression independent of routine update. |

## 3. 快速交付执行契约
Routine changes run changed-component tests, diff and secret checks; commit and push under product's own branch/PR policy. Build affected binaries once. Promote only the needed release unit using existing publisher; no unrelated full-suite or sibling availability as routine approval gates. Full integration checks run asynchronously or risk-triggered. Data/authentication/authorization/rollback changes require corresponding compatibility and recovery evidence. No backup restoration that erases newer identity/task/business data. Do not change either product's permissions to make the process pass.
Status is separately SOURCE_QUALIFIED, BUILT, STAGED, ACTIVATED, VERIFIED or ROLLED_BACK/UNCERTAIN/BLOCKED. Git push, systemd-run acceptance, or HTTP 200 alone is not production success. MCP tool catalog refresh/host qualification is a separate release surface.

## 4. 双向复用清单（截至 2026-11-28）
| Proven source | Share with sibling | Evidence / limits |
|---|---|---|
| Zoria simple release contract | Next | zoria_fast_release.py server/agent/status/component; independently supervised rollback, drain protocol, cache reuse, parallel staging. Filesystem/git/ssh/desktop hot-swap supported by compatible Agent according to Zoria source docs; browser still requires lifecycle handoff, not arbitrary hot swap. |
| Zoria readiness and rollback | Next | Exact executable identity + authenticated same-session readiness; keep journal, preserve existing Chrome. See AGENT_POST_UPDATE_READY_ROLLBACK_2026-10-15.md and ZORIA_AGENT_UPGRADE_DRAIN_PROTOCOL_R0_2026-10-18.md. |
| Next routing/ledger/executor | Zoria | scripts/next/dual_agent_route.py, dual_agent_ledger.py, dual_agent_executor.py; commit 0b6e5a841733df5497355cefd2bf48a8892326a1. Reservation before send; sticky denial; stale attempt rejection; reconciliation before failover. Tests and manual real two-channel journal succeeded; continuous adapter orchestration not yet deployed. |
| Next incremental package | Zoria | scripts/next/build_component_release.sh; gateway build 31.8s, package 4.72 MB; agent build 25.87s on Z890, same SHA 046bbbc rolled to XPS then Z890 with independent signed telemetry. These are specific measured runs, not guarantees. |
| Next signed artifact relay | Zoria | commit 046bbbc70de702175b84d2dd55cd7f31ef89ea82; isolated HTTP+PG18+Agent full file roundtrip 196631 bytes, four chunks/five signed receipts. Candidate only; no public file-transfer MCP tool yet. |

References: [Zoria simple release contract](https://github.com/star8592/zoria-control/blob/main/docs/operations/SIMPLE_RELEASE_CONTRACT.md), [Zoria ready rollback](https://github.com/star8592/zoria-control/blob/main/docs/operations/AGENT_POST_UPDATE_READY_ROLLBACK_2026-10-15.md), [Next lifecycle](https://github.com/star8592/DevControl-Next/blob/main/docs/operations/AI_NATIVE_SOFTWARE_LIFECYCLE_STANDARD.md). Read the [canonical access runbook](CROSS_PROJECT_ACCESS_AND_AUTH_LESSONS.md) before remote work.

## 5. 接入顺序
P0: each repo links this standard; compare real release implementation and retain local isolation; normalize machine-readable receipts, current/LKG verification and release status. P1: adopt proven local watchdog and task-drain interfaces; canonical dependency-aware component planning; safe dual-engine orchestration through already approved adapters. P2: component hot-swap with ABI/worker lifecycle compatibility, cross-host build scheduling, shared regression fixtures, actual physical fault injection. No new release gate or shared privileged service is implied. Each project records status and evidence separately. Future improvements update this canonical standard and link exact source/receipt; sibling evaluates/adopts through its own normal process.
