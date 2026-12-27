"""Offline checks for Remix DS. No private workspace or remote service is required."""
from itertools import product
import json
import os
import re
import runpy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class DesignSystems(unittest.TestCase):
    def lookup(self, *args, stdin="", ok=True):
        with tempfile.TemporaryDirectory() as tmp:
            broken = Path(tmp) / "broken"
            broken.write_text("not a data directory")
            result = subprocess.run(
                [sys.executable, "-B", str(ROOT / "core" / "library.py"), "ds", *args],
                env={**os.environ, "HOME": tmp, "REMIX_HOME": str(broken)},
                cwd=tmp, input=stdin, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0 if ok else 2, result.stderr)
        return result.stdout if ok else result.stderr

    def test_coverage_and_analogies(self):
        rows = json.loads(self.lookup("--json", "--standard"))
        ids = {a+"."+b for a, b in product(("button", "menu", "dialog", "toast", "switch", "pager"),
               ("carbon", "fluent", "primer", "patternfly", "uswds"))}
        self.assertEqual(len(rows), len(ids))
        self.assertEqual({r["id"] for r in rows}, ids)
        self.assertEqual({r["id"] for r in rows if r["scope"] == "Adjacent"},
                         {"menu.uswds", "toast.uswds", "switch.uswds"} |
                         {i for i in ids if i.startswith("pager.")})
        for row in rows:
            self.assertTrue(row["url"].startswith("https://"))
            for field in ("section", "reviewed", "guidance", "limit", "try", "cue"):
                self.assertTrue(row[field])

    def test_modes_filters_and_unknown(self):
        shared = self.lookup("toast", "--json", "--standard")
        self.assertEqual(shared, self.lookup("toast", "--personal", "--json"))
        self.assertEqual(len(json.loads(shared)), 5)
        self.assertEqual(len(json.loads(self.lookup("--system", "primer", "--json"))), 6)
        self.assertEqual(self.lookup("dialog.primer"), self.lookup("dialog", "--system", "primer"))
        self.assertIn("No match", self.lookup("dialog.primer", "--system", "fluent", ok=False))
        self.assertIn("No match", self.lookup("typo", ok=False))

    def test_button_lookup(self):
        shared = self.lookup("button", "--standard", "--json")
        self.assertEqual(shared, self.lookup("button", "--personal", "--json"))
        rows = json.loads(shared)
        self.assertEqual(len(rows), 5)
        for row in rows:
            self.assertEqual(row["id"], "button." + row["system"])
            self.assertEqual(row["scope"], "Direct")
        self.assertEqual(self.lookup("button.carbon"), self.lookup("button", "--system", "carbon"))

    def test_rule_lab_sources_match_offline_lookup(self):
        html = (ROOT/"tools/rule-lab/index.html").read_text(encoding="utf-8")
        data = html.split("/*LIBRARY_START*/", 1)[1].split("/*LIBRARY_END*/", 1)[0]
        snapshot = json.loads(data)
        records = {r["id"]: r for r in json.loads(self.lookup("--json", "--standard"))}
        links = html.split("const inquiries={", 1)[1].split("const inExperiment=", 1)[0]
        references = set(re.findall(r"'([a-z]+[.][a-z]+)'", links))
        self.assertEqual(len(snapshot), len(references))
        self.assertEqual({r["id"] for r in snapshot}, references)
        for record in snapshot:
            self.assertEqual(record, records[record["id"]])
        for component in ("switch", "pager"):
            self.assertTrue(any(r["component"] == component for r in snapshot))
            self.assertEqual(len(json.loads(self.lookup(component, "--json", "--standard"))), 5)
        self.assertIn("toast.primer", references)
        self.assertIn("dialog.carbon", references)

    def test_review_dates_are_local_to_each_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            ds = runpy.run_path(str(ROOT / "core" / "design_systems.py"))
            copy = Path(tmp) / "README.md"
            original = ds["records"]()
            before = ds["LIBRARY"].read_text(encoding="utf-8")
            first = next(iter(original))
            old = "**Reviewed** " + original[first]["reviewed"]
            copy.write_text(before.replace(old, "**Reviewed** 2025-01-02", 1), encoding="utf-8")
            original[first]["reviewed"] = "2025-01-02"
            self.assertEqual(ds["records"](copy), original)
            copy.write_text(before.replace(old, "**Reviewed** 2025-02-29", 1), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, first):
                ds["records"](copy)

    def test_single_passage_only(self):
        source = "actionable notifications persist"
        html = f"<script>{source}</script><nav>{source}</nav><p>Actual actionable  <b>notifications</b> persist.</p>"
        out = self.lookup("toast.carbon", "--extract", stdin=html)
        self.assertIn("Actual " + source, out)
        self.assertEqual(out.count(source), 1)
        for bad in ("no match", html + html):
            self.assertIn("Expected one matching", self.lookup("toast.carbon", "--extract", stdin=bad, ok=False))
        self.assertIn("one source", self.lookup("menu", "--extract", stdin=html, ok=False))


if __name__ == "__main__":
    unittest.main()
