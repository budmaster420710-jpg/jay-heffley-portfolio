"""Check the published HTML, internally linked files, and monitor manifest."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "projects"
pages = sorted(ROOT.glob("*.html")) + sorted(PROJECTS.glob("*.html"))
issues = []


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.h1 = 0
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids[attrs["id"]] += 1
        if tag == "h1":
            self.h1 += 1
        for attr in ("href", "src", "poster"):
            if attr in attrs:
                self.links.append(attrs[attr])


sources = {page: page.read_text(encoding="utf-8") for page in pages}
docs = {page: Document(source) for page, source in sources.items()}
local_links = 0
for page, doc in docs.items():
    name = page.relative_to(ROOT)
    if doc.h1 != 1:
        issues.append(f"{name}: expected exactly one h1")
    for anchor, count in doc.ids.items():
        if count != 1:
            issues.append(f"{name}: duplicate #{anchor}")
    for raw in doc.links:
        if not raw or raw == "#":
            issues.append(f"{name}: empty link")
            continue
        link = urlsplit(raw)
        if link.scheme or link.netloc:
            continue
        local_links += 1
        part = unquote(link.path)
        if not part:
            target = page
        elif part.startswith("/"):
            target = (ROOT / part.lstrip("/")).resolve()
        else:
            target = (page.parent / part).resolve()
        if target.is_dir():
            target /= "index.html"
        label = f"{name} → {raw}"
        if not target.is_relative_to(ROOT) or not target.is_file():
            issues.append(f"{label}: missing local file")
        elif link.fragment and target in docs and unquote(link.fragment) not in docs[target].ids:
            issues.append(f"{label}: missing destination ID")
    if re.search(r"\blorem ipsum\b|\bcoming soon placeholder\b|\bTBD\b", sources[page], re.I):
        issues.append(f"{name}: unfinished copy")

home = docs[ROOT / "index.html"]
cases = [page for page in pages if page.parent == PROJECTS and page.stem != "reliability"]
for page in cases:
    if page.stem not in home.ids or not page.with_suffix(".md").is_file():
        issues.append(f"{page.stem}: index entry or downloadable README missing")
    for marker in ("Where to start", "Why I built it", "How I used or tested it", "What I changed"):
        if marker not in sources[page]:
            issues.append(f"{page.stem}: missing {marker}")
    if "build-log" not in docs[page].ids:
        issues.append(f"{page.stem}: missing recorded test section")

manifest = json.loads((ROOT / "health-manifest.json").read_text(encoding="utf-8"))
for entry in manifest["pages"]:
    path = ROOT / entry["path"].lstrip("/")
    if path.is_dir():
        path /= "index.html"
    for marker in entry["contains"]:
        if marker not in sources.get(path, "").replace("&amp;", "&"):
            issues.append(f"{entry['path']}: missing monitor marker {marker!r}")
for entry in manifest["videos"]:
    path = ROOT / entry["path"].lstrip("/")
    if not path.is_file():
        issues.append(f"{entry['path']}: missing recording")
    else:
        with path.open("rb") as stream:
            if stream.read(8)[4:] != b"ftyp":
                issues.append(f"{entry['path']}: missing MP4 signature")
        if not any(f'src="..{entry["path"]}"' in sources[page] for page in cases):
            issues.append(f"{entry['path']}: not referenced by a case study")
if issues:
    raise SystemExit("\n".join(issues))
print(f"Passed: {len(pages)} pages, {len(cases)} case studies, {local_links} local links/assets, {len(manifest['videos'])} recordings")
