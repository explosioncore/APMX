# APMX

APMX (AI Predictive Music Cross-Matching Engine) is a CPU-first research project for recognizing sung lyrics and matching them to a local song catalog. The first prototype inspects audio from disk using Python's standard library. Sung-lyric transcription, song matching, live capture, and streaming are research milestones. There are no recognition results yet.

## Run the prototype

Use Python 3.10 or later. From the repository root, run the following command with a local uncompressed PCM WAV file.

```sh
python apmx.py path/to/recording.wav
```

The command reads audio in bounded blocks and reports channel count, sample rate, sample width, frame count, and duration as JSON. It does not write to the input file. No GPU, network access, or Python packages are required.

If you already have FFmpeg, you can try converting MP3 or MP4 media to a separate WAV file. The command selects the first audio stream, and `-n` protects existing output files. This conversion path awaits verification.

```sh
ffmpeg -n -i input.mp4 -map 0:a:0 -ac 1 -ar 16000 -c:a pcm_s16le working.wav
python apmx.py working.wav
```

See [the research plan](docs/research.md) for experiments and reporting. To contribute, open an issue describing the proposed change or submit a pull request with reproduction steps and credit for sources and contributors. Keep recordings and lyric references local unless their rights holders authorize redistribution.

The prototype code and documentation are available under the [MIT License](LICENSE).
