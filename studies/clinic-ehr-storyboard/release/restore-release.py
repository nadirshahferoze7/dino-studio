"""Restore and verify the published Woodland Clinic delivery from a Git checkout."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile


def sha256(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def verify(path, expected):
    actual = sha256(path)
    if actual != expected:
        raise SystemExit(f"{path.name}: SHA-256 {actual} does not match {expected}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    release = Path(__file__).resolve().parent
    scene = release.parent
    args.output.mkdir(parents=True, exist_ok=True)
    names = ("Woodland_Clinic_Walkthrough.mp4",
             "Woodland_Clinic_Interactive_v2_1_Narrated.html",
             "Dino_EHR_Storyboard_v3.pdf", "LinkedIn_Post.txt",
             "Woodland_Clinic_LinkedIn_Post.txt")
    destinations = [args.output / name for name in names]
    for path in destinations:
        if path.exists():
            parser.error(f"Choose an empty output directory. {path} already exists.")

    checksums = dict(line.split("  ", 1)[::-1]
                     for line in (release / "DELIVERABLES.sha256").read_text().splitlines())
    with tempfile.TemporaryDirectory(dir=args.output) as scratch:
        staged = [Path(scratch) / name for name in names]
        with staged[0].open("wb") as video:
            for line in (release / "VIDEO_PARTS.sha256").read_text().splitlines():
                digest, name = line.split("  ", 1)
                part = release / "video-parts" / name
                verify(part, digest)
                video.write(part.read_bytes())
        subprocess.run([sys.executable, str(scene / "interactive/v2/export-preview.py"),
                        str(staged[1])], check=True)
        staged[2].write_bytes((scene / names[2]).read_bytes())
        for path in staged[3:]:
            path.write_bytes((release / path.name).read_bytes())
        for path in staged:
            verify(path, checksums[path.name])
        for path, destination in zip(staged, destinations):
            path.replace(destination)
            print(f"Verified {destination}")


if __name__ == "__main__":
    main()
