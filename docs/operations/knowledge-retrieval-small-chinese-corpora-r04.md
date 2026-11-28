# Small Chinese knowledge corpus retrieval — R04
Date: 2026-11-28. Receiving project: writing-doctor / Emma Education OS issue #11.

## Problem and customer value
Existing explicit-tag routing misses queries containing a known tag inside a sentence and two-character method queries. Goal: low-cost, traceable retrieval of internal teaching candidates; not automated evaluation of a student's text.

## Sources and alternatives
- SQLite official FTS5 documentation: https://www.sqlite.org/fts5.html — trigram supports substring matching but full-text queries shorter than three Unicode characters do not match.
- SQLite implementation: https://github.com/sqlite/sqlite/blob/master/ext/fts5/fts5_tokenize.c — moving upstream source, not a pinned dependency.
- Current exact-tag retrieval: simple, no additional dependency, misses contextual strings.
- FTS5 trigram full-phrase query: mature built-in index, public-domain SQLite, fast in the small experiment; unsuitable for complete long input phrases and two-character MATCH queries without additional query processing.
- Bidirectional literal match over title/tags after grade/genre/current-version filtering: no extra dependency, transparent evidence and easy abstention; full scan grows with corpus size, does not handle negation, synonyms or semantic diagnosis. Chosen only for current small corpus. Vector/graph retrieval and custom tokenizers deferred until larger corpus and independent evaluation justify them.

## Reproducible experiment
SQLite 3.46.1 in-memory, 15 actual internal method candidates, 20 authored synthetic prompts (not blind validation); 100 repeats per query for timing. Exact tag 14/20, 0.1379 ms/query; FTS5 full phrase 15/20, 0.0084 ms/query; literal matching 20/20, 0.1378 ms/query. Four expected abstentions included. 22/22 local unit tests pass. Timing is one local microbenchmark; no production extrapolation. FTS trial is not a comparison against optimized segmented/BM25 or semantic retrieval. Prompts intentionally include known tags; accuracy not representative of real customer text.

## Integration and limits
Adapter: https://github.com/star8592/writing-doctor/blob/a6cf62403d8a75ac17af4baa0a0bbbd1ef6a97fd/emma_knowledge/knowledge_search.py
Read-only CLI: https://github.com/star8592/writing-doctor/blob/a4926edf5a784f2c1d3c3f2280b392f48a29f5b0/emma_knowledge/knowledge_context_cli.py
Full experiment files benchmark_search.py, benchmark-v04.json, test_search.py retained in local R04 package; not all committed. No student text, production database or credentials stored in EngineeringOS. Internal-only candidate provenance required; metadata is not a privacy detector. No actual model or website integration, release, revenue or market feedback yet.

## Reuse
For small versioned Chinese knowledge registries, start with deterministic search and evidence/abstain contract; use FTS5 if scale or measured latency requires it, with query segmentation and short-query fallback evaluated separately. Test on independent paraphrases, negations, distractors, grade/genre mismatch and unknown questions before expanding to actual diagnostic use. Preserve provenance and never expose unapproved candidates as authoritative. Do not assert deployment in other projects merely because this record exists.
