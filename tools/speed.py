#!/usr/bin/env python3
"""Change the speed of a finished SDR video and write an MP4."""

import argparse
from pathlib import Path
import shutil
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path, help="path for a new .mp4 file")
    parser.add_argument("--speed", type=float, default=1.2, help="0.5–2.0 (default: 1.2)")
    parser.add_argument("--fps", type=int, default=30, help="output frames per second (default: 30)")
    args = parser.parse_args()

    if not 0.5 <= args.speed <= 2.0:
        parser.error("--speed must be between 0.5 and 2.0")
    if args.fps < 1:
        parser.error("--fps must be positive")
    if not args.input.is_file():
        parser.error(f"input file not found: {args.input}")
    if args.output.suffix.lower() != ".mp4":
        parser.error("output must end in .mp4")
    if args.output.exists() or args.output.is_symlink():
        parser.error(f"output already exists: {args.output}")
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg is None:
        parser.error("install FFmpeg and add it to PATH")

    try:
        with tempfile.TemporaryDirectory(dir=args.output.parent) as scratch:
            encoded = Path(scratch) / "encoded.mp4"
            command = [
                ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin",
                "-i", str(args.input.resolve()),
                "-map", "0:V:0", "-map", "0:a:0?",
                "-map_metadata", "-1", "-map_chapters", "-1",
                "-vf", f"settb=AVTB,setpts=PTS/{args.speed}",
                "-af", f"atempo={args.speed}",
                "-r", str(args.fps), "-fps_mode", "cfr",
                "-c:v", "libx264", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart",
                str(encoded),
            ]
            subprocess.run(command, check=True)
            # Publish the completed file without overwriting a concurrent output.
            args.output.hardlink_to(encoded)
    except subprocess.CalledProcessError:
        parser.exit(1, "FFmpeg could not encode the video. See its error above.\n")
    except OSError as error:
        parser.exit(1, f"Could not write {args.output}: {error}\n")

    print(args.output)


if __name__ == "__main__":
    main()
