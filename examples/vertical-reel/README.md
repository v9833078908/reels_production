# Vertical reel example

A four-second, silent 1080 × 1920 composition with editable HTML text and a timed overlay. It uses no client material or external media. The local GSAP dependency is loaded from `node_modules`, so previewing and rendering do not fetch a script from a CDN.

Requires Node.js 22.12 or newer, npm, and FFmpeg on your PATH. Installation requires network access. HyperFrames may also access the network for browser setup or fonts. From this directory:

```sh
npm ci
npm run check
npm run preview
```

Open the URL printed by the preview command. Change the text and animation in `compositions/title.html`. To export an MP4 locally:

```sh
npm run render
```

The render command prints the output path. The example is intentionally silent.

If HyperFrames cannot find a browser, run `npx --no-install hyperframes browser ensure`. To use an existing Chrome installation, set `PRODUCER_HEADLESS_SHELL_PATH` to the browser executable before rendering.
