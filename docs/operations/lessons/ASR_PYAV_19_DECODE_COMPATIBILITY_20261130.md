# Local ASR decoder compatibility: faster-whisper 1.2.1 / PyAV 19

2026-11-30 · reusable, bounded experimental finding

## Reproducer and external evidence

A local offline ASR smoke test with faster-whisper 1.2.1, PyAV 19.0.2, CTranslate2 4.9.0 and NumPy 2.5.5 failed before inference when passing a WAV path: `TypeError: open() got an unexpected keyword argument 'metadata_errors'`. The upstream reports [#1589](https://github.com/SYSTRAN/faster-whisper/issues/1589) and [#1492](https://github.com/SYSTRAN/faster-whisper/issues/1492) document the compatibility issue.

## Alternatives and minimal experiment

- Pin a compatible PyAV release: smallest dependency change, but validate the specific environment and lockfile.
- Adopt a verified upstream fix: avoid maintaining a workaround, but test the release against the actual audio workload.
- Reuse system FFmpeg as a decoder and pass a float32 NumPy waveform to the existing model: useful where FFmpeg is already a qualified dependency; adds subprocess and memory overhead.

The third option worked in an isolated offline experiment using FFmpeg 8.0.1:

```python
pcm = subprocess.check_output([
    "ffmpeg", "-nostdin", "-v", "error", "-i", audio_path,
    "-f", "f32le", "-ar", "16000", "-ac", "1", "pipe:1"
])
segments, info = model.transcribe(
    np.frombuffer(pcm, dtype=np.float32), language="en", beam_size=1
)
```

A synthetic five-second utterance generated with eSpeak NG, using faster-whisper-small, CPU INT8, two threads and local cached weights, produced two timestamped English segments with the expected text. Observed elapsed time including model loading was approximately 1.90 seconds; baseline path decoding failed. This is a smoke test, not a benchmark or production acceptance. The result has no student/customer audio or proprietary source attached.

## Adoption boundaries

Bound input size and process runtime before exposing this adapter to untrusted workloads; prefer streaming or bounded segments over accumulating long decoded audio in memory. Verify dependency and FFmpeg build licenses before redistribution. Test decoding equivalence, sample counts, multiple formats, representative audio quality, failure behavior and resource use on each receiving project. Do not downgrade the ASR model to fix a decoder error. Retain the prior working version and rollback path. No production release or cross-project adoption is claimed here.
