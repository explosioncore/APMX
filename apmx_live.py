#!/usr/bin/env python3
"""APMX 0.2 — lyric recognition from a microphone or WAV file."""
from __future__ import annotations
import argparse
import tempfile
import time
from pathlib import Path
import numpy as np
import sounddevice as sd
import soundfile as sf
from faster_whisper import WhisperModel
from rapidfuzz import fuzz, process

def load_reference(path: str | None) -> list[str]:
    if not path:
        return []
    content = Path(path).read_text(encoding="utf-8")
    return [line.strip() for line in content.splitlines()
            if line.strip() and not (line.strip().startswith("[") and line.strip().endswith("]"))]

def best_match(transcript: str, reference_lines: list[str]):
    if not reference_lines or not transcript.strip():
        return None, 0.0
    result = process.extractOne(transcript, reference_lines, scorer=fuzz.token_set_ratio)
    if result is None:
        return None, 0.0
    phrase, score, _ = result
    return phrase, round(float(score), 1)

def report_transcript(transcript, start, end, refs, threshold):
    timestamp = f"[{start:7.1f}s–{end:7.1f}s]"
    if not transcript:
        print(f"\n{timestamp} No clear words recognized.")
        return
    print(f"\n{timestamp} Heard: {transcript}")
    phrase, score = best_match(transcript, refs)
    if phrase is not None:
        label = "LIKELY TEXT MATCH (heuristic)" if score >= threshold else "weak text match"
        print(f"  {label} | similarity={score:.1f}/100")
        print(f"  Reference: {phrase}")

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--wav", type=Path, help="transcribe a local WAV file instead of using the microphone")
    p.add_argument("--reference-lyrics", help="UTF-8 text file, one lyric phrase per line")
    p.add_argument("--model", default="small", help="tiny, base, small, medium, large-v3")
    p.add_argument("--language", default="en")
    p.add_argument("--seconds", type=float, default=5.0, help="microphone window length in seconds")
    p.add_argument("--overlap", type=float, default=1.0, help="microphone window overlap in seconds")
    p.add_argument("--device", default="cpu", choices=["cpu", "cuda"])
    p.add_argument("--compute-type", default=None)
    p.add_argument("--sample-rate", type=int, default=16000, help="microphone capture sample rate")
    p.add_argument("--threshold", type=float, default=65.0,
                   help="Heuristic text-similarity threshold, not probability")
    args = p.parse_args()
    if args.wav is None and (args.seconds <= 0 or args.overlap < 0 or args.overlap >= args.seconds):
        p.error("--seconds must be positive and --overlap must be >= 0 and < --seconds")
    if args.wav is not None:
        try:
            wav_info = sf.info(args.wav)
        except (OSError, RuntimeError) as error:
            p.error(f"cannot open WAV {args.wav}: {error}")
        if wav_info.format not in {"WAV", "WAVEX", "RF64"} or wav_info.frames <= 0:
            p.error(f"expected a non-empty WAV file: {args.wav}")
    refs = load_reference(args.reference_lyrics)
    compute_type = args.compute_type or ("int8" if args.device == "cpu" else "float16")
    print("\\nAPMX 0.2 — Live Lyric Recognition & Cross-Matching")
    print("Loading Faster-Whisper model; first run may download model files...")
    model = WhisperModel(args.model, device=args.device, compute_type=compute_type)
    print(f"Model ready: {args.model} | device={args.device}")
    print(f"Reference phrases: {len(refs)}" if refs else "No reference file: transcription-only mode.")
    if args.wav is not None:
        print(f"Reading WAV: {args.wav}")
        segments, _info = model.transcribe(
            str(args.wav), language=args.language, beam_size=5,
            vad_filter=False, condition_on_previous_text=False)
        heard_words = False
        for segment in segments:
            transcript = segment.text.strip()
            if transcript:
                heard_words = True
                report_transcript(transcript, segment.start, segment.end, refs, args.threshold)
        if not heard_words:
            report_transcript("", 0.0, wav_info.duration, refs, args.threshold)
        return

    print("Allow microphone access. Press Ctrl+C to stop.")
    n = int(args.seconds * args.sample_rate)
    overlap_n = int(args.overlap * args.sample_rate)
    step_n = n - overlap_n
    started = time.monotonic()
    count = 0
    try:
        # First window is full length. Later windows reuse the previous tail.
        first = sd.rec(n, samplerate=args.sample_rate, channels=1, dtype="float32")
        sd.wait()
        window = np.asarray(first[:, 0], dtype=np.float32)
        while True:
            count += 1
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp:
                wav_path = Path(tmp.name)
            try:
                sf.write(str(wav_path), window, args.sample_rate)
                segments, _info = model.transcribe(
                    str(wav_path), language=args.language, beam_size=5,
                    vad_filter=False, condition_on_previous_text=False)
                transcript = " ".join(seg.text.strip() for seg in segments).strip()
            finally:
                wav_path.unlink(missing_ok=True)
            t0 = (count - 1) * step_n / args.sample_rate
            t1 = t0 + args.seconds
            report_transcript(transcript, t0, t1, refs, args.threshold)
            if overlap_n:
                nxt = sd.rec(step_n, samplerate=args.sample_rate, channels=1, dtype="float32")
                sd.wait()
                fresh = np.asarray(nxt[:, 0], dtype=np.float32)
                window = np.concatenate((window[-overlap_n:], fresh))
            else:
                nxt = sd.rec(n, samplerate=args.sample_rate, channels=1, dtype="float32")
                sd.wait()
                window = np.asarray(nxt[:, 0], dtype=np.float32)
    except KeyboardInterrupt:
        print(f"\\nStopped. Runtime: {time.monotonic()-started:.1f}s. APMX session ended.")

if __name__ == "__main__":
    main()
