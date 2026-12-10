# APMX 0.2 — Live Lyric Recognition & Cross-Matching

See `APMX_Full_Project_Documentation.pdf` for the complete project readout, prior-art notes, architecture, ethical principles, evaluation plan, and roadmap.

## Current capability
- Captures live microphone audio in short windows (default 5 seconds).
- Uses pretrained Faster-Whisper to transcribe microphone audio or a local WAV file.
- Optionally compares recognized text with lines in a local UTF-8 lyric reference file using RapidFuzz.
- Uses true overlapping windows: the default 1-second overlap is reused from the previous window.
- Deletes each temporary WAV after transcription.

## Not yet implemented
No model training, vocal separation, searchable lyric database, semantic lyric retrieval, melody comparison, calibrated confidence, or AI-origin detection. A fuzzy score is a heuristic similarity score, not a probability and not proof of copying.

## Requirements
Python 3.10+ recommended. See `requirements.txt`. On Linux, `sounddevice` may require PortAudio development libraries. The first model run downloads model files; later inference can run locally.

## Windows
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe .\apmx_live.py --model small --device cpu
```

## Ubuntu / Debian
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python ./apmx_live.py --model small --device cpu
```

## Compare a WAV file against supplied lyrics
Create a UTF-8 text file with one reference phrase per line. On Windows, run:

```powershell
.\.venv\Scripts\python.exe .\apmx_live.py --wav "song.wav" --reference-lyrics "lyrics.txt" --model small
```

APMX prints the recognized text, its timestamp in the file, and the closest reference phrase for each segment. Omit `--reference-lyrics` for transcription only or omit `--wav` to use the microphone.

On Linux, use:

```bash
.venv/bin/python ./apmx_live.py --wav "song.wav" --reference-lyrics "lyrics.txt" --model small
```

Press Ctrl+C to stop. See `PROJECT_SCOPE.md` and `RELEASE_NOTES.md` for boundaries and provenance. This package has not been validated on the user's specific hardware.
