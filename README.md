# Reels Production Studio

A local starter kit for editing vertical videos with FFmpeg, Whisper, and HyperFrames. Use the FFmpeg tool to retime a finished reel and the editable 9:16 example to learn how to place a timed overlay.

## Install

To clone the repository and run the speed tool, install Git, Python 3.10+, and FFmpeg 5.1+ with the `libx264` encoder. The tool uses the Python standard library.

| Platform | Install prerequisites |
| --- | --- |
| macOS with Homebrew | `brew install git python ffmpeg` |
| Ubuntu 24.04 | `sudo apt update && sudo apt install git python3 ffmpeg` |
| Windows with WSL 2 | Open an Ubuntu 24.04 terminal in WSL and use the Ubuntu command. |

If needed, set up your platform first. [Install Homebrew on macOS](https://brew.sh/) · [Install WSL on Windows](https://learn.microsoft.com/en-us/windows/wsl/install)

Clone the repository and check that the speed tool starts.

```sh
git clone https://github.com/v9833078908/reels_production.git
cd reels_production
python3 tools/speed.py --help
```

## Quick start

Create a folder for local footage from the repository root.

```sh
mkdir -p local
```

Copy a finished clip to `local/input.mp4`, then run:

```sh
python3 tools/speed.py local/input.mp4 local/input-1.2x.mp4 --speed 1.2
```

To try it without your own footage, generate a six-second sample with a test tone.

```sh
mkdir -p local
ffmpeg -n -f lavfi -i 'testsrc2=size=360x640:rate=25:duration=6' \
  -f lavfi -i 'sine=frequency=440:duration=6' \
  -c:v libx264 -c:a aac local/sample.mp4
python3 tools/speed.py local/sample.mp4 local/sample-1.2x.mp4 --speed 1.2
ffprobe -v error -show_entries format=duration -of default=nw=1 local/sample-1.2x.mp4
```

The result is an MP4 about five seconds long. Replace `local/sample.mp4` with your own finished clip. The tool changes video and audio speed together, preserves audio pitch, and keeps text already rendered into the picture in sync. It accepts speeds from 0.5× to 2× and exports H.264 at 30 fps by default. It takes the first video track, optionally takes the first audio track, and requires SDR input with even dimensions. Use a new output filename in an existing directory on a local filesystem that supports hard links.

## Edit a vertical reel

Open the [HyperFrames example](examples/vertical-reel/README.md) to preview a synthetic reel, change its overlay timing, and render it locally. HyperFrames requires Node.js and a compatible browser for preview and capture. The example documents its validated version.

The standard setup needs no `.env` file. Use [`.env.example`](.env.example) if HyperFrames needs an explicit path to a Chrome executable. The example README shows how to load it.

<img src="examples/vertical-reel/preview.jpg" alt="Vertical demo frame with a timed title on a dark green background" width="216">

## Production workflow

1. **Transcribe and outline.** Use a local Whisper implementation to get word timestamps, then confirm the wording and choose the hook, cuts, and closing line. [MLX Whisper for Apple Silicon](https://github.com/ml-explore/mlx-examples/blob/main/whisper/README.md) supports `word_timestamps=True`. Plan for an initial model download.
2. **Cut and caption.** Place subtitles and overlays against the edited timeline. Review selected frames for readability, face coverage, and interface-safe margins.
3. **Export and check.** Review the first and last frame, verify audio sync, and measure loudness. If your delivery calls for −14 LUFS and a true peak of at most −1 dBTP, measure the encoded MP4 with FFmpeg's `ebur128=peak=true` filter.

Keep recordings, transcripts, project files and deliveries under the ignored `local/` directory or elsewhere outside this repository. The public example uses synthetic material and runs without API keys.

## Development

```sh
python3 -m unittest discover -s tests -v
```

The tests use FFmpeg and ffprobe to check timing, output format, silent input, and overwrite protection. See [Contributing](CONTRIBUTING.md) for what to include in a contribution. The kit is available under the [MIT License](LICENSE).
