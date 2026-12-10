import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


TOOL = Path(__file__).resolve().parents[1] / "tools" / "speed.py"


class SpeedTest(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.source = self.root / "source clip.mp4"
        self.output = self.root / "output clip.mp4"

    def make_source(self, audio):
        command = [
            "ffmpeg", "-v", "error", "-f", "lavfi", "-i",
            "testsrc2=size=180x320:rate=25:duration=2.4",
        ]
        if audio:
            command += ["-f", "lavfi", "-i", "sine=frequency=440:duration=2.4"]
        subprocess.run(
            [*command, "-c:v", "libx264", "-c:a", "aac", str(self.source)],
            check=True,
        )

    def run_tool(self, *args):
        return subprocess.run(
            [sys.executable, str(TOOL), str(self.source), str(self.output), *args],
            capture_output=True, text=True,
        )

    def probe(self):
        raw = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_streams", "-show_format",
            "-of", "json", str(self.output),
        ])
        return json.loads(raw)

    def test_speeds_up_video_and_audio(self):
        self.make_source(audio=True)
        result = self.run_tool("--speed", "1.2")
        self.assertEqual(result.returncode, 0, result.stderr)
        probe = self.probe()
        video, audio = probe["streams"]
        self.assertEqual((video["codec_name"], audio["codec_name"]), ("h264", "aac"))
        self.assertEqual((video["width"], video["height"]), (180, 320))
        self.assertEqual(video["avg_frame_rate"], "30/1")
        self.assertEqual(int(video["nb_frames"]), 60)
        self.assertAlmostEqual(float(video["duration"]), 2.0, delta=0.034)
        self.assertAlmostEqual(float(audio["duration"]), 2.0, delta=0.05)

    def test_silent_video(self):
        self.make_source(audio=False)
        result = self.run_tool("--speed", "0.5")
        self.assertEqual(result.returncode, 0, result.stderr)
        probe = self.probe()
        self.assertEqual(len(probe["streams"]), 1)
        self.assertAlmostEqual(float(probe["format"]["duration"]), 4.8, delta=0.06)

    def test_existing_output_is_preserved(self):
        self.make_source(audio=False)
        self.output.write_bytes(b"existing file")
        self.assertNotEqual(self.run_tool().returncode, 0)
        self.assertEqual(self.output.read_bytes(), b"existing file")


if __name__ == "__main__":
    unittest.main()
