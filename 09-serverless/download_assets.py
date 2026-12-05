"""Download the checksummed Module 09 assets listed in asset_manifest.json.

Files that are already present are re-verified instead of downloaded again.
Run from anywhere: the files are written next to this script.

    python download_assets.py
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path
from urllib.request import urlopen

MODULE_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = MODULE_DIR / "asset_manifest.json"

# Manifest key -> local file name used by the homework and the Dockerfile.
ASSETS = {
    "model": "hair_classifier_v1.onnx",
    "external_data": "hair_classifier_v1.onnx.data",
    "sample_image": "sample.jpeg",
}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def download(url: str, path: Path) -> None:
    partial = path.with_name(path.name + ".part")
    with urlopen(url, timeout=60) as response, partial.open("wb") as out:
        shutil.copyfileobj(response, out)
    partial.replace(path)


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    failures = 0
    for key, filename in ASSETS.items():
        entry = manifest[key]
        path = MODULE_DIR / filename
        if not path.is_file():
            print(f"Downloading {filename} ...")
            try:
                download(entry["url"], path)
            except OSError as error:
                print(f"  FAILED: {error}")
                failures += 1
                continue

        actual = sha256_file(path)
        if actual == entry["sha256"]:
            print(f"OK        {filename}  {actual}")
        else:
            print(f"MISMATCH  {filename}  {actual} (expected {entry['sha256']})")
            failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
