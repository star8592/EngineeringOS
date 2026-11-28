# Asset provenance and differential host tests

2026-11-28 · Reusable engineering lesson from ChromaticScienceLab R84. No private media included.

1. File names and embedded comments are hypotheses, not authoritative provenance. Retrieve independently from the vendor's exact product download pages; record origin URL, version/date, byte length and SHA-256. Compare parsed numerical data too. The Pocket 3 and Mavic 3 official D-Log M to Rec.709 V1 CUBE downloads returned byte-identical data despite different product pages and release dates. This finding applies to the exact files only, not all firmware, devices, licenses or workflows. Vendor guidance still restricts interchangeability.
2. When two outputs are byte-identical, distinguish genuine equivalence from stale state, caching or incorrect selection. Use isolated synthetic fixtures and deliberately different transforms with known outputs (identity, monochrome, channel swap); compare actual outputs, not just UI success notifications. These affine controls establish selection and mapping, but do not discriminate interpolation/grid resolution: add a nonlinear localized probe for that purpose.
3. Host availability is a separate condition: independent reference execution does not count as target-app acceptance. Record disconnection explicitly and preserve task state. Do not change production controls or invent acceptance.

Source: https://github.com/star8592/ChromaticScienceLab/blob/main/evidence/unified-r84/official-reference-and-mimo-diagnostics.md . Keep official assets and private media out of shared knowledge repositories; preserve source links and hashes.
