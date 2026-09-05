"""That every relative link in the repository's pages points at something.

The 2026-09-03 regroup moved every top-level folder and swept the paths in the
tree, and three files were not in the sweep: `references.md` carried 88 links
into folders that no longer existed, `CHANGELOG.md` 34 and
`vendor/permlib/README.md` 2. They stayed that way for two days because nothing
read them: `front_page.py` reads numbers, `measure.py --check` reads results
files, and a link is neither. A path beside a citation borrows the citation's
credit, so a dead one in references.md is the worst place for it.

Every tracked Markdown and HTML page is read here, every relative link, `href`
or `src` is resolved against the page's own directory, and one miss fails the
run. Anchors are stripped rather than checked, and external links are not
fetched: whether a DOI still resolves is not this repository's claim.
"""

import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
MARKDOWN_LINK = re.compile(r"\]\(([^)\s#]+)(?:#[^)]*)?\)")
HTML_REFERENCE = re.compile(r'(?:href|src)="([^"#?]+)')
EXTERNAL = ("http://", "https://", "mailto:", "data:", "/")


def tracked(pattern):
    listing = subprocess.run(["git", "ls-files", pattern], cwd=ROOT, check=True,
                             capture_output=True, text=True).stdout
    return [ROOT / line for line in listing.splitlines()]


def targets(page):
    pattern = HTML_REFERENCE if page.suffix == ".html" else MARKDOWN_LINK
    return [match.group(1) for match in pattern.finditer(page.read_text(encoding="utf-8"))]


def main():
    missing = 0
    for page in tracked("*.md") + tracked("*.html"):
        for target in targets(page):
            if target.startswith(EXTERNAL):
                continue
            if not (page.parent / target).exists():
                print(f"{page.relative_to(ROOT)}: {target}")
                missing += 1
    print(f"{missing} links point at nothing" if missing else "every relative link resolves")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
