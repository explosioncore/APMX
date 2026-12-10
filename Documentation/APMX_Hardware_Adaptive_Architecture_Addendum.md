# APMX Hardware-Adaptive Processing Architecture — Addendum

**Project:** APMX — AI Predictive Music Cross-Matching Engine  
**Status:** Design decision / planned capability  
**Date:** December 4, 2026

## Decision

APMX should aim to support all practical processing paths rather than require one specific processor or graphics vendor. The design goal is a **hardware-adaptive processing layer** that detects available hardware, checks which acceleration backends are actually supported by the installed software stack, and chooses a compatible execution path.

The target remains one codebase for Windows and Debian-based Linux (including Ubuntu). The operating systems do not need to run simultaneously.

## Hardware paths

| Processing path | Intended role | Current status |
|---|---|---|
| CPU | Universal baseline; should work without a dedicated GPU | Implemented in the prototype as the default |
| NVIDIA GPU | GPU acceleration through CUDA when drivers, CUDA libraries, and model runtime are compatible | Optional CUDA selection exists; compatibility must be tested |
| AMD GPU | GPU acceleration through a supported backend such as ROCm where the OS, GPU, and framework combination is supported | Not implemented or validated |
| Intel GPU | Acceleration through an appropriate supported backend where hardware and framework support exist | Not implemented or validated |

**Important:** “Support all of the above” is the project direction, not a claim that every device is currently supported. GPU acceleration depends on exact hardware, operating system, drivers, runtime libraries, and model-framework support. The CPU path should remain available as a reliable fallback.

## Proposed adaptive selection behavior

1. Detect CPU architecture, memory, and available accelerator devices.
2. Identify compatible installed backends (for example, CUDA or another framework-supported provider).
3. Check model compatibility, available memory, and precision options.
4. Select the best verified backend for the current task.
5. Fall back to CPU if accelerator initialization fails or is unsupported.
6. Report the selected device, backend, model, and reason for fallback in the session log.
7. Allow a user override for troubleshooting and reproducible benchmarking.

The program must not infer that a GPU is usable merely because a device is present. It should perform a small initialization or capability check before selecting it.

## APMX predictive-analysis design

The broader predictive AI design should combine distinct evidence channels rather than collapse everything into one opaque score:

- **Lyric transcription:** estimate the words sung in the audio.
- **Exact and near-verbatim lyric retrieval:** identify matching phrases and ordered passages in a permitted reference collection.
- **Semantic lyric retrieval:** surface text with similar meaning, while treating it as a weak and potentially noisy signal.
- **Melodic and musical similarity:** compare pitch contours, note sequences, rhythm, and audio representations as future capabilities.
- **Recording fingerprinting:** identify identical or near-identical recordings; this is not the same as composition similarity.
- **AI-origin research:** estimate whether audio resembles known generated-music distributions, with explicit limits around unseen generators and transformations.
- **Evidence calibration:** keep scores separate, measure false positives, calibrate confidence on held-out data, and allow “insufficient evidence.”

The word “predictive” should mean evidence-based candidate retrieval and calibrated estimates, not unsupported predictions or automatic judgments about a creator.

## Current prototype boundary

APMX 0.2 currently provides live microphone capture, Faster-Whisper transcription, and optional fuzzy comparison against a local lyric text file. The CPU path is the default; an optional CUDA setting is present. The prototype does not currently implement automatic hardware discovery, AMD GPU support, Intel GPU support, lyric-corpus search, source separation, semantic matching, melody comparison, calibrated confidence, or AI-origin classification.

## Engineering principles

- Keep CPU support as the baseline.
- Make accelerator backends modular and optional.
- Do not make users install vendor-specific GPU stacks unless they want that acceleration.
- Log hardware and backend choices for reproducibility.
- Benchmark identical samples and settings across Windows and Linux.
- Benchmark transcription accuracy and latency separately; faster execution does not necessarily mean better recognition.
- Provide a clear fallback path when a GPU is unsupported.
- Test on real hardware before advertising compatibility.

## Next implementation milestones

1. Add hardware and backend detection without changing transcription behavior.
2. Add a capability report and explicit backend selection.
3. Add a tested NVIDIA CUDA path and CPU fallback.
4. Research and prototype AMD acceleration on supported combinations.
5. Research and prototype Intel acceleration on supported combinations.
6. Build a benchmark suite for speed, memory use, stability, and lyric-recognition quality.
7. Only publish compatibility claims for tested hardware/software combinations.

## Provenance

This addendum records the project owner's preference for broad hardware compatibility (“all of the above”) and the collaboratively discussed adaptive architecture. It was documented with AI assistance. It does not claim that the hardware backends are already implemented or tested.
