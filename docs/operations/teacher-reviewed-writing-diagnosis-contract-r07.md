# Teacher-reviewed writing diagnosis contract — R07
Date: 2026-11-29. Receiving project: star8592/writing-doctor / Emma Education OS.

## Research basis
- Knollmeyer et al., *Evaluating Retrieval Augmented Generation: A Comprehensive Review of Evaluation Dimensions, Question Types, and Application*, published 16 June 2026: RAG evaluation should separate context relevance, faithfulness, answer relevance, correctness and citation quality, with dataset and run configuration traceability. https://link.springer.com/article/10.1007/s42979-026-05134-x
- Tseng, Chen & Dong, *A meta-synthesis of automatic writing evaluation research: trends and developments over a decade*, published 04 March 2026: AWE is useful for surface-level writing, while limitations remain for higher-order writing such as argumentation; treat AWE as an adjunct to human feedback, not replacement. https://link.springer.com/article/10.1007/s11423-026-10601-6
- Competitor scan: 浣石智阅 documents teacher editing, batch workflows and teacher confirmation; 作文说 documents template-based batch correction and export; Alibaba Cloud offers a model-based correction assistant. Therefore generic correction, export and human confirmation are table stakes, not defensible differentiation. https://waterstone.me/faq.html ; https://oss.zuowenshuo.cn/ ; https://help.aliyun.com/zh/model-studio/composition-correction-assistant

## Engineering decision
Build an explicit contract between retrieval and any future model:
1. Original-text evidence must be an exact substring with Unicode code-point start/end offsets.
2. Every proposed method must exist in the retrieved allowlist and match version, source, grade and genre.
3. The model may return at most five diagnosis candidates, or abstain.
4. No numeric score, full replacement essay, invented learner context or unsupported method.
5. Teacher confirmation is mandatory; output remains private and non-public.
6. A Python validator rejects fabricated excerpts, wrong offsets, unapproved method/source, scope mismatch, duplicate diagnoses and missing review state.
7. A local teacher workbench is available without API calls, upload, autosave or cloud persistence.

## Evaluation protocol
Separate retrieval relevance, evidence faithfulness, provenance, grade/genre fit, actionability, abstention and learner agency. Test positive queries, paraphrases, negation, mixed issues, out-of-scope grade/genre, unknown issues, prompt injection and legitimate literary choices. At least two domain reviewers should independently rate blind cases; report each dimension separately. Synthetic fixtures do not establish production accuracy.

## R07 verification
- 55 Python tests passed, including exact evidence, offsets, source/version allowlist, teacher review, snapshot integrity, privacy flag, and symlink/path rejection.
- 6 Node workbench logic assertions passed; HTML static structure checks passed.
- Local snapshot created from 14 sources, 23 current method candidates and 24 versions; provenance audit returned pass.
- Chromium browser navigation was blocked by this runtime's policy; interactive browser acceptance is not claimed.
- No LLM was connected, no student work was processed, no production deployment or customer sale occurred.

## Reusable pattern
For professional knowledge tools, preserve the chain: user input → retrieved candidate with provenance → constrained model proposal → deterministic validator → human confirmation → outcome measurement. Keep model quality, retrieval quality and real learning outcomes as separate claims.

## Reusable implementation references
- Contract validator: https://github.com/star8592/writing-doctor/blob/main/emma_knowledge/diagnostic_contract.py
- Provenance audit: https://github.com/star8592/writing-doctor/blob/main/emma_knowledge/audit_knowledge.py
- Guarded retrieval: https://github.com/star8592/writing-doctor/blob/main/emma_knowledge/guarded_search.py
- Teacher workbench: https://github.com/star8592/writing-doctor/blob/main/tools/diagnostic-workbench.html
- Evaluation rubric: https://github.com/star8592/writing-doctor/blob/main/evaluation/rag-writing-rubric-v1.json
