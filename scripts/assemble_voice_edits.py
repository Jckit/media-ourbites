"""Join selected 48 kHz takes losslessly and record sample offsets for alignment."""
import hashlib
import json
from pathlib import Path
import wave

ROOT = Path(__file__).resolve().parents[1]
RATE = 48000


def check_continuity(spec):
    """Keep protected dialogue together through critical beats."""
    for span in spec.get("continuous", []):
        if not (0 <= span["start"] < span["end"] and any(
            key == span["take"] and first <= span["start"] and last >= span["end"]
            for key, first, last, _ in spec["cuts"]
        )):
            raise ValueError(f"Split voice passage: {span['reason']}")


def assemble(plan, output):
    spec = json.loads(plan.read_text(encoding="utf-8"))
    check_continuity(spec)
    paths = {}
    for key, (name, sha) in spec["sources"].items():
        path = ROOT / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
            raise ValueError(f"Different performance for {key}")
        paths[key] = path
    cuts = []
    output.parent.mkdir(exist_ok=True, parents=True)
    with wave.open(str(output), "wb") as track:
        track.setparams((1, 3, RATE, 0, "NONE", "not compressed"))
        for key, start, end, gap in spec["cuts"]:
            first, last = round(start*RATE), round(end*RATE)
            with wave.open(str(paths[key])) as take:
                if take.getparams()[:3] != (1, 3, RATE) or not 0 <= first < last <= take.getnframes() or gap < 0:
                    raise ValueError(f"Invalid format or cut in {key}")
                take.setpos(first)
                cuts.append(dict(take=key, start=first, end=last, destination=track.tell()))
                track.writeframesraw(take.readframes(last-first))
                track.writeframesraw(bytes(3*round(gap*RATE)))
    sha = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(".cuts.json").write_text(json.dumps(dict(sha256=sha, cuts=cuts), indent=2))
    return sha


if __name__ == "__main__":
    import sys
    print(assemble(Path(sys.argv[1]), Path(sys.argv[2])))
