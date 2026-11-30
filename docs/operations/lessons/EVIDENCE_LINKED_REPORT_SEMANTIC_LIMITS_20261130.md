# Literal evidence validation is not semantic report validation
2026-11-30 — isolated synthetic-input experiment.

An existing Qwen3-4B Q4_K_M GGUF was reused in a temporary local CPU-only Ollama runtime. The installed llama-cli could not load its implementation library; no shared runtime was modified. The structured JSON prompt requested observations, verbatim evidence references and next steps only. Synthetic evidence contained two correct mathematical utterances: a common-denominator procedure and 1/2 + 1/4 = 3/4.

Observed: generation returned schema-conforming JSON in 25.13 seconds including the request/model load. Both evidence quotes were exact. A Rust contract verified the student and evidence IDs and literal quote containment. Nevertheless the model speculated that the learner might not fully understand the method or result verification. The supplied evidence did not establish that weakness.

Lesson: schema validation, identity-scoped references and exact quotations are necessary but not sufficient. Keep observed facts, interpretation, uncertainty and proposed exercises distinct. A correct answer is not proof of comprehensive mastery, nor proof of a specific weakness. Require meaningful human review and test contradiction, unsupported claims and missing evidence before publication. Do not silently convert model suggestions into facts. Record original failures as regression fixtures; do not polish them out of the experiment.

Sources: https://docs.ollama.com/capabilities/structured-outputs ; https://docs.ollama.com/import ; https://huggingface.co/unsloth/Qwen3-4B-GGUF . No actual child data, production deployment or broad model-quality conclusion. Check exact dependency/model licensing before deployment.
