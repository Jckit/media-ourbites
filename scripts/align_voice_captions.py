"""Measure review-only word cues locally; audio and receipts stay in ignored out/."""
from __future__ import annotations

import argparse
import hashlib
import json
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--model", default="base.en")
    args = parser.parse_args()
    output = args.output.resolve()
    if not output.is_relative_to((ROOT / "out").resolve()) or output.exists():
        parser.error("Choose a new output file inside ignored out/")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        parser.error("Install faster-whisper in a local environment; see styles/SPOKEN-COPY.md")
    with wave.open(str(args.audio), "rb") as reader:
        duration = reader.getnframes() / reader.getframerate()
    model = WhisperModel(args.model, device="cpu", compute_type="int8",
                         download_root=str(ROOT / "out/caption-models"), cpu_threads=4)
    segments, _ = model.transcribe(str(args.audio.resolve()), language="en",
                                   word_timestamps=True, beam_size=5,
                                   condition_on_previous_text=False)
    words = []
    for segment in segments:
        for word in segment.words or []:
            start = max(0, word.start)
            end = min(duration, word.end)
            if not word.word.strip() or end <= start:
                continue
            words.append({"text": word.word.strip(), "startSourceSeconds": start,
                          "endSourceSeconds": end,
                          "lineId": "asr", "confidence": word.probability})
    if not words:
        raise SystemExit("No word cues produced; inspect the audio")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        "timingBasis": "asr-word-timestamps-unreviewed", "humanApproved": False,
        "sourceAudioSha256": hashlib.sha256(args.audio.read_bytes()).hexdigest(),
        "sourceAudioDurationSeconds": duration, "model": args.model,
        "transcript": " ".join(w["text"] for w in words), "words": words,
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Measured {len(words)} review word cues over {duration:.3f}s; listening/correction still required")


if __name__ == "__main__":
    main()
