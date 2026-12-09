"""Inspect an uncompressed PCM WAV file without modifying it."""

import argparse
import json
import wave
from pathlib import Path


def inspect_wav(path: Path) -> dict:
    with path.open("rb") as source, wave.open(source, "rb") as audio:
        channels = audio.getnchannels()
        sample_width = audio.getsampwidth()
        sample_rate = audio.getframerate()
        frame_size = channels * sample_width
        expected_frames = audio.getnframes()
        if not expected_frames:
            raise ValueError("WAV contains no complete audio frames")

        frames = 0
        while block := audio.readframes(min(8192, max(1, 65536 // frame_size))):
            if len(block) % frame_size:
                raise ValueError("WAV ends with an incomplete audio frame")
            frames += len(block) // frame_size
        if frames != expected_frames:
            raise ValueError(f"truncated WAV: expected {expected_frames} frames, read {frames}")

    return {
        "channels": channels,
        "sample_rate_hz": sample_rate,
        "sample_width_bits": sample_width * 8,
        "frames": frames,
        "duration_seconds": frames / sample_rate,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="path to a PCM WAV file")
    args = parser.parse_args()
    try:
        report = inspect_wav(args.input)
    except (OSError, ValueError, EOFError, wave.Error) as error:
        parser.exit(1, f"apmx: {error or 'incomplete WAV header'}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
