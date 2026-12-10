# Vertical reel example

A four-second, silent 1080 × 1920 composition with editable HTML text and a timed overlay. It uses no client material or external media. The local GSAP dependency is loaded from `node_modules`, so previewing and rendering do not fetch a script from a CDN.

## Set up and run

Install an LTS release of Node.js (22.12 or newer) with npm, and make sure FFmpeg is on your PATH. Installation and initial browser or font downloads require network access. [Download Node.js](https://nodejs.org/en/download) · [Install FFmpeg](../../README.md#install)

From the repository root, enter the example directory and install its dependencies.

```sh
cd examples/vertical-reel
npm ci
```

From `examples/vertical-reel`, check and preview the composition:

```sh
npm run check
npm run preview
```

Open the URL printed by the preview command. Change the text and animation in `compositions/title.html`. To export an MP4 locally, also from `examples/vertical-reel`, run:

```sh
npm run render
```

The render command prints the output path. The example is intentionally silent. No `.env` file is needed for the normal workflow.

## Browser setup

If HyperFrames cannot find a browser, run this from `examples/vertical-reel`:

```sh
npx --no-install hyperframes browser ensure
```

To use an installed Chrome executable, run this from the repository root if you don't already have a `.env` file.

```sh
cp .env.example .env
```

Edit `.env` and set `PRODUCER_HEADLESS_SHELL_PATH` to the full executable path. Quote paths that contain spaces.

```sh
PRODUCER_HEADLESS_SHELL_PATH="/path/to/Chrome executable"
```

Load the file into your current shell from the repository root, then return to the example to run the commands above:

```sh
set -a
. ./.env
set +a
cd examples/vertical-reel
```

The setting applies to commands launched from that shell; repeat the loading step in a new shell.
