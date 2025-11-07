#!/usr/bin/env python3
"""
mp3_to_wav_mono.py

Converts all .mp3 files from an INPUT directory to mono .wav files in an OUTPUT directory.

Features:
- Auto-installs required Python libraries if missing (pydub, imageio-ffmpeg).
- Uses system ffmpeg if available; otherwise downloads/uses a bundled ffmpeg via imageio-ffmpeg.
- Preserves subfolders with --recursive.
- Optional sample rate conversion and overwrite control.

Usage:
  python mp3_to_wav_mono.py
  python mp3_to_wav_mono.py --input /path/to/INPUT --output /path/to/OUTPUT
  python mp3_to_wav_mono.py --recursive
  python mp3_to_wav_mono.py --sample-rate 16000
  python mp3_to_wav_mono.py --overwrite
"""

import argparse
import logging
import sys
import subprocess
from pathlib import Path
from typing import Optional

def _pip_install(packages: list[str]) -> None:
    cmd = [sys.executable, "-m", "pip", "install", "--upgrade", *packages]
    try:
        subprocess.check_call(cmd)
    except subprocess.CalledProcessError as e:
        print(f"ERROR: Failed to install {packages}. Pip exit code {e.returncode}.", file=sys.stderr)
        raise

def _ensure_deps():
    """Ensure pydub and imageio-ffmpeg are importable. Install if needed."""
    try:
        import pydub
    except Exception:
        print("Installing Python dependencies: pydub, imageio-ffmpeg ...")
        _pip_install(["pydub", "imageio-ffmpeg"])

    try:
        from pydub import AudioSegment
        from pydub.utils import which
    except Exception as e:
        print("ERROR: Could not import pydub after installation.", file=sys.stderr)
        raise e

_ensure_deps()
from pydub import AudioSegment
from pydub.utils import which

def _ensure_ffmpeg_available() -> None:
    if which("ffmpeg") is not None:
        return

    try:
        import imageio_ffmpeg
        ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()
        AudioSegment.converter = ffmpeg_path
        try:
            AudioSegment.ffmpeg = ffmpeg_path
        except Exception:
            pass
        print(f"Using bundled ffmpeg: {ffmpeg_path}")
    except Exception as e:
        print(
            "ERROR: ffmpeg was not found on the system and the fallback download failed.\n"
            "Please install ffmpeg manually and re-run this script.\n"
            "  - macOS (brew): brew install ffmpeg\n"
            "  - Ubuntu/Debian: sudo apt-get install ffmpeg\n"
            "  - Windows: https://ffmpeg.org/download.html",
            file=sys.stderr,
        )
        raise e

def convert_mp3_to_wav_mono(mp3_path: Path, wav_path: Path, sample_rate: Optional[int]) -> None:
    audio = AudioSegment.from_file(mp3_path, format="mp3")
    audio = audio.set_channels(1).set_sample_width(2)  # mono, 16-bit
    if sample_rate:
        audio = audio.set_frame_rate(sample_rate)

    wav_path.parent.mkdir(parents=True, exist_ok=True)
    audio.export(wav_path, format="wav")

def find_mp3s(root: Path, recursive: bool) -> list[Path]:
    patterns = ["*.mp3", "*.MP3"]
    files: list[Path] = []
    for pat in patterns:
        files.extend(root.rglob(pat) if recursive else root.glob(pat))
    return files

def main():
    parser = argparse.ArgumentParser(description="Convert MP3 files in INPUT to mono WAV in OUTPUT.")
    parser.add_argument("--input", "-i", type=Path, default=Path("INPUT"), help="Input folder (default: ./INPUT)")
    parser.add_argument("--output", "-o", type=Path, default=Path("OUTPUT"), help="Output folder (default: ./OUTPUT)")
    parser.add_argument("--recursive", "-r", action="store_true", help="Recurse into subdirectories of INPUT")
    parser.add_argument("--sample-rate", "-sr", type=int, default=None,
                        help="Target sample rate for WAV (e.g., 16000). If omitted, keep original.")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing WAV files if present")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose logging")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s"
    )

    _ensure_ffmpeg_available()

    args.input.mkdir(parents=True, exist_ok=True)
    args.output.mkdir(parents=True, exist_ok=True)

    mp3_files = find_mp3s(args.input, args.recursive)
    if not mp3_files:
        logging.info(f"No MP3 files found in {args.input.resolve()}" + (" (recursive)" if args.recursive else ""))
        return

    converted = 0
    skipped = 0
    failed = 0

    for mp3 in mp3_files:
        rel: Path = mp3.relative_to(args.input) if args.recursive else Path(mp3.name)
        out_path = args.output / rel.with_suffix(".wav")

        if out_path.exists() and not args.overwrite:
            logging.info(f"Skipping (exists): {out_path}")
            skipped += 1
            continue

        try:
            logging.info(f"Converting: {mp3} -> {out_path}")
            convert_mp3_to_wav_mono(mp3, out_path, args.sample_rate)
            converted += 1
        except Exception as e:
            logging.error(f"Failed: {mp3} ({e})")
            failed += 1

    logging.info(f"Done. Converted: {converted}, Skipped: {skipped}, Failed: {failed}")

if __name__ == "__main__":
    main()
