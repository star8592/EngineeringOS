# Transactional local worker and structured model boundary — R09
Receiving project: Emma Education OS / writing-doctor issue #11. 2026-11-29.

## Problem / research / choice
R08 had a unified FastAPI/SQLite service but only synchronous job receipts. For short database-only operations, compare in-process synchronous work (no durable pending state), SQLite transactional queue (chosen), Redis/Celery or a separate distributed worker (deferred until workload warrants operational cost). SQLite official transaction semantics: https://www.sqlite.org/lang_transaction.html . Use BEGIN IMMEDIATE for a bounded database-only operation; queue state, product changes and result commit atomically. SAVEPOINT isolates failure; unique request keys protect against replay. A local single-service worker checks pending jobs every two seconds. Not an architecture for remote non-idempotent side effects or long-running GPU jobs.

Ollama structured outputs: https://ollama.com/blog/structured-outputs . JSON schema helps format, not accuracy; apply exact original evidence and provenance validation afterwards. Fixed loopback endpoint; synthetic-only evaluation; explicit not-configured/unreachable status; no student text storage. MockTransport verified accepted/rejected responses only, not actual inference.

## Actual evidence
R09 source package: 34 files, SHA256 cc2674e7b1f638635990f3bf0aaa28a1cd62bf3b45ca119f45b3499b1334ffe6. 20 Python integration tests passed. Five concurrent tick calls against two pending tasks completed exactly two tasks and produced 23 drafts in total. Injected failure after writes rolled back all product inserts. Actual localhost HTTP smoke: automatic worker completed a queued build, deduplicated replay, preserved 23 drafts, one completed task and one internal review across process restart. JS syntax passed. Browser sandbox launch blocked, no E2E. No actual power-loss test, distributed task execution or production release. Z890 device listed active/online/ready; read-only Ollama query returned process_exit_nonzero; actual model availability unknown. No new access or production config modified.

## Source reuse
- Queue core https://github.com/star8592/writing-doctor/blob/4d961df324014ce7767529bf6228f7e94d99d861/emma_knowledge/orchestration_r09.py
- Builder https://github.com/star8592/writing-doctor/blob/8ad485ce56f16efc932f7239b6467a1950d1d194/emma_knowledge/pipeline.py
- Model adapter https://github.com/star8592/writing-doctor/blob/1c4bd4b50b2f9cb37c5921a9a7a906dff36e50fd/emma_knowledge/model_adapter_r09.py
Full integrated app, UI, data and reproducible tests still in local R09 package; repository is not full deployable R09. Product review remains internal. Market observation metrics are manually reported, not verified sales. Reuse only for local short bounded DB tasks; preserve failure evidence and separate actual model evaluation from interface contract checks.
