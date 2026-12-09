# APMX project scope

**APMX — AI Predictive Music Cross-Matching Engine**

- First priority: lyric recognition and matching.
- Operating mode: live analysis.
- Target platforms: 64-bit Windows and Debian-based Linux (including Ubuntu), one Python codebase.

## Long-term purpose
A transparent research and analysis system that retrieves candidate relationships between lyrics and musical passages, including cases where recording, vocalist, arrangement, or genre has changed. It should show evidence and uncertainty, not make automatic accusations.

## Planned engines
1. **Lyric Intelligence Engine** — sung-lyric transcription; exact phrase overlap; near-verbatim phrase matching; semantic lyric similarity; sequence/order analysis; timestamps.
2. **Musical Similarity Engine** — melody/contour comparison, rhythm and arrangement features, embeddings, similarity retrieval. Distinct from identifying the same recording.
3. **Recording Fingerprint Engine** — near-identical recording detection. Chromaprint is a candidate component, but it is designed for near-identical audio, not general composition matching.
4. **AI-Origin Analysis Engine** — experimental human/AI/AI-assisted signal analysis with dataset, generator, and transformation caveats. It must not declare authorship from audio alone.
5. **Evidence and Calibration Layer** — separate scores for separate evidence types, calibration on held-out data, abstention when evidence is weak, human review.

## Important distinctions
- **Lyric transcription:** what words appear to be sung?
- **Lyric reuse retrieval:** do these words or their sequence resemble a reference lyric?
- **Semantic similarity:** do different words express similar meaning? This can produce false positives and is not proof of copying.
- **Melodic similarity:** do musical note sequences or contours resemble one another?
- **Recording fingerprinting:** is this the same or nearly the same audio recording?
- **AI-music detection:** does audio contain features associated with generated-music distributions? It does not prove who wrote or owns the work.

## Ethical operating rules
- Never label a result “plagiarism” or “copyright infringement” as an automated conclusion.
- Present candidate matches, matched passages, timestamps, method, score meaning, and limitations.
- Keep exact overlap, approximate wording, semantic resemblance, melody resemblance, and recording identity as separate evidence channels.
- Calibrate scores on representative, licensed test data; never call a raw fuzzy score a probability.
- Support “no reliable match found” and “insufficient evidence.”
- Respect copyright, privacy, consent, and dataset/model licenses.
- Publish evaluation methods, limitations, and reproducible test cases.
