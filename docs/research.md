# Research plan

## Audio acquisition

Start with local PCM WAV files on a CPU. Verify sample counts and duration with synthetic fixtures. Next, test MP3 and MP4 extraction through optional FFmpeg and record the decoder version and input stream selected. Then simulate playback by delivering timestamped chunks at the original playback rate. Test live desktop capture separately on Windows and Linux before investigating Icecast and Shoutcast.

## Transcription and song matching

Evaluate a small quantized whisper.cpp model as an offline CPU candidate for sung-lyric transcription. Use authorized reference recordings and their corresponding lyrics locally. Keep distinct vocal mixes separate and use an instrumental edition, when available, to measure false recognition. Repeat selected runs with vocal isolation only after collecting a baseline from the original mix.

Measure transcription and matching independently. Report word error rate as substitutions plus deletions plus insertions divided by reference word count. Document normalization and report false triggers separately for instrumental inputs. For song matching, report top-1 accuracy and false matches on out-of-catalog inputs. Choose thresholds on development tracks and evaluate on different tracks before generalizing. A small catalog is suitable for exploratory tests.

## Reproduction

Record the commit, OS, CPU, RAM, thread count, model version and quantization, input edition, preprocessing, and evaluation settings. Report wall-clock time, real-time factor (processing time divided by audio duration), and peak memory. For paced or live runs, also report time to first usable match and dropped audio. Keep original recordings and lyrics outside the checkout and put working copies and private results in the ignored `local/` directory.
