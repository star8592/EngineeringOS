# Validate multilingual synthetic speech fixtures before scoring ASR
2026-11-30 · experimentally observed failure in a six-market smoke test

An eSpeak NG Japanese fixture generated from mixed kanji/kana text produced repeated spoken English "Chinese letter" rather than the intended Japanese words. Whisper Small, Large V3 and Qwen3-ASR 1.7B all exhibited related recognition anomalies. The input was defective; the resulting scores cannot rank Japanese ASR capability.

Reproduce the generator issue with eSpeak NG phoneme output (no microphone or user audio):
```sh
espeak-ng -q -v ja -x '今日は分数の足し算を勉強します。'
espeak-ng -q -v ja -x 'きょうはぶんすうのたしざんをべんきょうします。'
```
The first output repeatedly contains language switches and English phonemes for Chinese letter; the second removes those explicit artifacts. The corrected kana synthetic input lasted 2.79 seconds. Large V3 produced a 0.40 raw normalized character edit rate; Qwen3-ASR 1.7B 0.60. Neither result establishes Japanese classroom accuracy; synthetic pronunciation is still a confound. The original defective scores are preserved for reproducibility but excluded from model selection.

A separate Mandarin synthetic sentence matched exactly under Qwen3-ASR 1.7B on CPU float32; English also matched exactly. This is one sentence each, not proof of production accuracy. Avoid rankings of models or languages based on tiny synthetic samples, unnormalized simplified/traditional scripts, or mismatched decoding/runtime settings.

Sources: https://github.com/espeak-ng/espeak-ng ; https://github.com/QwenLM/Qwen3-ASR ; https://github.com/SYSTRAN/faster-whisper . Reuse complete cached model assets only after verifying files, model revisions and local load. Existing candidate codecs and speaker studies remain bounded synthetic tests. See [earlier codec and multilingual screening](OPUS_ASR_SPEAKER_CODEC_BASELINE_20261130.md).

For native-language evaluation, validate audible content and text alignment before scoring, record license and consent, use multiple representative adult speakers and authorized classroom recordings when available, report language-specific normalization, CER/WER, insertion/deletion/substitution, latency and resource cost. Separate fixture defects from ASR errors. Do not publish real student data or voiceprints. No production deployment claimed.
