# Contributing

For a bug report, include your OS, tool versions, the exact command, and the error message. Reproduce the issue with synthetic or redistributable media and redact any identifying data from logs.

For a pull request, keep the change focused, explain how to verify it, and run:

```sh
python3 -m unittest discover -s tests -v
```

For changes to the HyperFrames example, also run the checks described in its README. Use original or redistributable assets with their source and license documented. Keep recordings, transcripts, generated renders, and credentials out of the commit. Review `git diff --cached --stat` and `git diff --cached` before pushing.
