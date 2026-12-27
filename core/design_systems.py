"""Small, offline lookup for the shared Design Systems Library."""
from datetime import date
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys

LIBRARY = Path(__file__).resolve().parents[1] / "library" / "design-systems" / "README.md"
HOSTS = {"carbon": "www.carbondesignsystem.com", "fluent": "fluent2.microsoft.design",
         "primer": "primer.style", "patternfly": "www.patternfly.org",
         "uswds": "designsystem.digital.gov"}
COMPONENTS = ("button", "menu", "dialog", "toast", "switch", "pager")


def arguments(cmd):
    cmd.add_argument("topic", nargs="?", help="button, menu, dialog, toast, switch, pager or one ID, e.g. button.carbon")
    cmd.add_argument("--system", choices=sorted(HOSTS))
    output = cmd.add_mutually_exclusive_group()
    output.add_argument("--json", action="store_true", help="Output records for a Rule Lab snapshot")
    output.add_argument("--extract", action="store_true",
                        help="Locate one passage in source HTML or text supplied on stdin")


def records(path=LIBRARY):
    text = path.read_text(encoding="utf-8")
    rows = {}
    for block in text.split("\n### ")[1:]:
        title, body = block.split("\n", 1)
        key, name = title.split(" · ", 1)
        component, system = key.split(".", 1)
        fields = re.findall(r"^\*\*(\w+)\*\* (.+)$", body, re.M)
        row = {k.lower(): v.strip() for k, v in fields}
        if (key in rows or component not in COMPONENTS or system not in HOSTS
                or set(row) != {"source", "reviewed", "scope", "guidance", "limit", "try", "cue"}
                or len(fields) != len(row) or not all(row.values())
                or row["scope"] not in ("Adjacent", "Direct")):
            raise ValueError("Invalid or repeated design system entry: " + key)
        reviewed = row.pop("reviewed")
        try:
            if date.fromisoformat(reviewed).isoformat() != reviewed:
                raise ValueError
        except ValueError:
            raise ValueError("Expected YYYY-MM-DD for " + key) from None
        link = re.fullmatch(r"\[([^\]]+)\]\((https://[^\s)]+)\)", row.pop("source"))
        if not link or not link[2].startswith("https://" + HOSTS[system] + "/"):
            raise ValueError("Check the official source for " + key)
        rows[key] = dict(row, id=key, name=name, component=component, system=system,
                         section=link[1], url=link[2], reviewed=reviewed)
    if len(rows) != len(COMPONENTS) * len(HOSTS):
        raise ValueError("Incomplete design systems coverage")
    return rows


class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = None

    def handle_starttag(self, tag, attrs):
        if not self.skip and tag in {"script", "style", "nav", "svg", "noscript", "template"}:
            self.skip = tag

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = None

    def handle_data(self, text):
        if not self.skip:
            self.parts.append(text)


def extract(row, source):
    parser = VisibleText()
    parser.feed(source)
    parser.close()
    plain = " ".join(" ".join(parser.parts).split())
    matches = list(re.finditer(re.escape(row["cue"]), plain, flags=re.I))
    if len(matches) != 1:
        raise ValueError("Expected one matching passage. Check the rendered page at " + row["url"])
    match = matches[0]
    return plain[max(0, match.start() - 100):match.end() + 180]


def run(args):
    rows = [r for r in records().values()
            if args.topic in (None, r["component"], r["id"])
            and args.system in (None, r["system"])]
    if not rows:
        raise ValueError("No match. Choose button, menu, dialog, toast, switch, pager or an ID such as button.carbon.")
    if args.extract:
        if len(rows) != 1 or sys.stdin.isatty():
            raise ValueError("Pipe one source page into ds <id> --extract.")
        print("Source text for review only", rows[0]["url"])
        print(extract(rows[0], sys.stdin.read()))
    elif args.json:
        print(json.dumps(rows, ensure_ascii=False, indent=2).replace("<", r"\u003c"))
    else:
        for row in rows:
            print("{id} · {name} · {scope} · {section}".format(**row))
            print(" ", row["guidance"])
            print("  Limit:", row["limit"])
            print("  Try:", row["try"])
            print(" ", row["url"], "· reviewed", row["reviewed"], "\n")
