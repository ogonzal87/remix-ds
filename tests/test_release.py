"""Check the shared notes, the bundled tool and attribution without opening a network connection."""
import base64
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
STUDIO = ROOT / "tools/rule-lab"
TOOL = STUDIO / "index.html"


class Release(unittest.TestCase):
    def test_bundled_tool_works_without_a_profile(self):
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home, REMIX_HOME=str(Path(home)/".remix"),
                       CODEX_HOME=str(Path(home)/".codex"))
            result = subprocess.check_output(
                [sys.executable, "-B", ROOT/"core/library.py", "path", "rule-lab", "--standard"],
                cwd=home, env=env, text=True,
            )
            self.assertEqual(result.strip(), str(TOOL))
            self.assertIn("Postpetal", TOOL.read_text(encoding="utf-8"))
            self.assertFalse((Path(home)/".remix").exists())

    def test_shared_notes_distinguish_sources_from_suggestions(self):
        for path in (ROOT/"library/decisions").glob("*.md"):
            sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]
            self.assertTrue(sections, path.name)
            for section in sections:
                with self.subTest(section=section.splitlines()[0]):
                    labels = re.findall(r"^\*\*([^*\n]+)\*\* ", section, re.M)
                    self.assertEqual(labels, ["Source summary", "Remix’s take", "Try"])
                    account, rest = section.split("**Remix’s take** ")
                    interpretation, experiment = rest.split("**Try** ")
                    self.assertRegex(account, r"\]\(https://[^)\s]+\)")
                    self.assertTrue(interpretation.strip() and experiment.strip())

    def test_tool_assets_are_local(self):
        html = TOOL.read_text(encoding="utf-8")
        for target in re.findall(r'<(?:script|link|img)\b[^>]*?\b(?:src|href)="([^"]+)"', html):
            if target.startswith("data:"):
                continue
            asset = (TOOL.parent / target).resolve()
            self.assertIn(ROOT, asset.parents)
            self.assertTrue(asset.is_file(), target)
        signatures = {"font/woff2": b"wOF2", "image/jpeg": b"\xff\xd8\xff"}
        content = (TOOL).read_text(encoding="utf-8")
        assets = re.findall(r"data:([^;,]+);base64,([a-zA-Z0-9+/=]+)", content)
        self.assertTrue(assets)
        for media, encoded in assets:
            self.assertIn(media, signatures)
            self.assertTrue(base64.b64decode(encoded, validate=True).startswith(signatures[media]))

    def test_license_notices(self):
        notice = (ROOT/"NOTICE.md").read_text(encoding="utf-8")
        for path, phrase in (
            (ROOT/"LICENSE", "MIT License"),
            (ROOT/"LICENSES/CC-BY-4.0.txt", "Attribution 4.0 International"),
            (ROOT/"LICENSES/DM-Sans-LICENSE.txt", "SIL OPEN FONT LICENSE"),
            (ROOT/"LICENSES/Instrument-Serif-LICENSE.txt", "SIL OPEN FONT LICENSE"),
        ):
            self.assertIn(phrase, path.read_text(encoding="utf-8"))
            self.assertIn(str(path.relative_to(ROOT)), notice)


if __name__ == "__main__":
    unittest.main()
