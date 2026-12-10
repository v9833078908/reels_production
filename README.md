# Reels Production Studio

A local starter kit for editing vertical videos with FFmpeg, Whisper, and HyperFrames. Use the FFmpeg tool to retime a finished reel and the editable 9:16 example to learn how to place a timed overlay.

## Quick start

The speed tool requires Python 3.10+ and FFmpeg 5.1+ with the `libx264` encoder. It uses the Python standard library. On macOS, install the tools with `brew install python ffmpeg`. On Ubuntu 24.04, use `sudo apt-get install python3 ffmpeg`.

From the repository root, run this example with synthetic footage and a test tone:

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
