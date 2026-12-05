# Research-first engineering workflow adoption register

Updated: 2026-12-03  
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

| Zoryvia website | [AGENTS.md](https://github.com/star8592/Zoryvia/blob/b1cf03d91e7c0e52db27a7a3a933963c838ee8e1/AGENTS.md) | Main entrypoint verified; [PR #361](https://github.com/star8592/Zoryvia/pull/361) candidate | On main (entrypoint); candidate release not activated |

## Adoption boundaries

- Each project retains its own security, data-isolation, release, rollback, authorization and product-quality contracts.
- Cross-project reuse means sharing source references, reproducible tests, adapters, lessons and versioned findings; it does not mean sharing credentials, private customer data, production databases or mutable runtime state.
- A project entrypoint link is only the first adoption step. Actual compliance is evidenced by the next real issue/PR/experiment, not by the existence of this register.
- This first pass covered the active repositories listed above. It is not an exhaustive audit of every repository in the account; dormant/legacy repositories and repos without an identified engineering entrypoint remain outside scope.

## Shared experiment proving the loop

[EXP-053 — Historical short-form video pipeline feasibility](../experiments/EXP-053-history-shortform-video-pipeline.md) records external model/license research, actual Z890 TTS generations, a no-Glyph ByT5 compatibility experiment, isolated ComfyUI tests, a public-domain asset and the current GPU blocker. It distinguishes verified results from pending end-to-end video generation and human quality acceptance.



[EXP-054 — Point-in-time availability for market and event data](../experiments/EXP-054-btc-point-in-time-availability.md) records a reusable no-lookahead contract: separate event time, source publication time, first-seen/ingestion/validation time and decision knowledge cutoff. Its 9/9 standard-library fixtures cover CFTC-style delayed release, macro revisions, historical backfill, missing publication timestamps and timezone normalization. This is a minimal temporal-semantics experiment only; live source ingestion, Z890 verification, database integration and strategy performance remain unverified. The originating [CryptoOpportunityLab BTCIS PR #10](https://github.com/star8592/CryptoOpportunityLab/pull/10) is still a draft and is not represented as merged or deployed.

## Reusable narrow static-site release experiment — 2026-12-03

- Problem and baseline: Zoryvia's video-specific release scope rejected unrelated tool-center changes; replacing a whole site from a stale branch would risk existing tools, video and checkout. Use the real current snapshot, not stale repo HTML, as baseline. The actual production snapshot was `20261203T023549Z-b1cf03d91e7c`.
- Research and comparison: reuse the existing Zoryvia snapshot/overlay/manifest/activation/rollback implementation and the EngineeringOS [rapid delivery architecture](SHARED_RAPID_DELIVERY_ARCHITECTURE.md), rather than install a new deployment framework. This iteration used known internal evidence; no new upstream dependency or fresh external benchmark was necessary. Compare full-site overwrite (rejected) with an exact additive overlay (selected).
- Minimal experiment and integration: [Zoryvia commit 04908896](https://github.com/star8592/Zoryvia/commit/049088968f229f51666191ae002d17013426ba06) adds the `--toolhub` profile to the existing publisher, preserves other paths, checks content-addressed assets and origin/public response bytes, and rejects catalog deletion, changed video/order pages, invalid or extra assets. 35 focused tests passed, including isolated positive/negative preflight fixtures. Actual read-only production snapshot rehearsal returned `DRY_RUN_PASS`, 386 candidate files, 3,272 link references, 12 rehearsal routes and four exact changed/added paths; zero retired paths. Existing release rollback rehearsal passed. Archive SHA256 `d0702e041350464c0cac23561accfb1273958b563bc79999ad55c02ba960a5bd`. The release was NOT activated; production verification and market feedback remain unknown. [Design and implementation record](https://github.com/star8592/Zoryvia/blob/049088968f229f51666191ae002d17013426ba06/docs/strategy/GLOBAL_TOOLHUB_DESIGN_V2.md).
- Adoption guidance: for other static products, adapt existing release profiles and compare actual baseline/candidate hashes; preserve all unrelated bytes; use immutable assets and existing atomic activation and rollback. Never treat a local rehearsal as a live deployment, or infer actual customer usage from link checks. No new privileged service, approval gate, or rollout to other projects is claimed.

## Production qualification and reproducible timestamp cache failure — 2026-12-03

- Follow-up to the narrow overlay rehearsal: the first live cutover failed origin byte verification for `/tools/center/en/` and the existing publisher returned `DONE_VERIFIED` rollback. The isolated rehearsal did not reveal the origin HTTP validator behavior. Actual conditional request with `If-Modified-Since: Thu, 01 Jan 1970 00:00:00 GMT` returned 304 from the specific Nginx namespace, whose HTML assets had epoch mtimes. Reuse the earlier fresh-home cache fix; [Zoryvia PR #365](https://github.com/star8592/Zoryvia/pull/365), merged `632cf3e5a76ad6a9409826d0193b86e483203b56`: exact tool-center prefix disables ETag/If-Modified-Since and sends no-cache. No broad CSP or authorization changes. Live scoped config repair used a backup, existing release lock, nginx -t and reload; four bilingual directory/index conditional requests returned 200, existing security headers unchanged, retired `/tools/` remained 410.
- Subsequent official release `20261203T110903Z-8a0a46c13ba6` returned `PUBLISHED_VERIFIED` from source `8a0a46c13ba631add277538da26640ff58152192`: 392 candidate files, four changed paths, zero retirements, 3272 link references, origin and public byte comparison and existing payment/support checks passed. Archive SHA256 `438de966d5e48955903c91272f90f566ae258082d3858dd2f4550742a544c40e`. Independent live Chromium 8/8 en/zh × 1440/1024/390/320 viewports validated 72 existing entries, filters, search, favorites persistence, keyboard and no overflow; zero third-party requests and page errors. This supersedes the earlier pending production qualification for the toolhub candidate, not every tool's full functional acceptance. Market feedback remains unmeasured.
- Reuse lesson: reproducible archive timestamps are not valid freshness identities for mutable HTML. Test conditional requests through real route-specific policy, content digest and actual browser behavior; preserve immutable asset naming and shared publisher rollback. An HTTP success code without body verification cannot establish current-version identity. Do not weaken postflight to force rollout.
- PDF compression experiment [Zoryvia 9a3f3cad](https://github.com/star8592/Zoryvia/tree/9a3f3cad5e3a7ca130728dc1c7eb7a626f253de8/marketing/toolhub_v2/pdf-compress-lab): pinned pdf-lib object-stream structural rewrite reduced a generated 24-page unpacked text/vector fixture by 45.26%; packed text/vector and 12-page image-only fixtures yielded zero savings. Independent Poppler pixel hashes at 72 DPI and extracted text matched for all tested pages. Keep original when no reduction. This is a synthetic feasibility experiment; forms, signatures, bookmarks, metadata, arbitrary documents and browser performance are not qualified. No PDF compression production feature claimed.
