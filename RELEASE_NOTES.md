# APMX 0.2 release notes

- Rebuilt as a Windows + Debian/Ubuntu Python package.
- Corrected overlapping capture: after the first full window, each new window reuses the previous window's final overlap samples and records only the new samples.
- Kept the prototype deliberately narrow: live microphone transcription and optional fuzzy comparison to a supplied lyric reference file.
- No model training, vocal separation, lyric database search, melody comparison, calibrated confidence, or AI-origin classification is implemented yet.
- Not validated on the user's specific computer, microphone, drivers, or GPU. Hardware testing is the next step.

## Attribution and provenance

The project concept, goals, and scope were directed by the project owner. Research synthesis, documentation, and prototype coding were produced with AI assistance (ChatGPT). This release does not claim that an AI system is a legal author or that the project owner independently wrote every line of code. Review third-party package and model licenses before redistribution.
