"""Render the repository's Markdown and check local links and footnote references."""

import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.anchors = set()
        self.links = []
        self.unresolved_notes = set()
        self.code_depth = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.anchors.add(attrs["id"])
        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "img" and attrs.get("src"):
            self.links.append(attrs["src"])
        if tag in ("pre", "code"):
            self.code_depth += 1

    def handle_endtag(self, tag):
        if tag in ("pre", "code"):
            self.code_depth -= 1

    def handle_data(self, data):
        # Pandoc leaves an undefined footnote reference visible in the rendered prose.
        if not self.code_depth:
            self.unresolved_notes.update(re.findall(r"\[\^[^\]\s]+\]", data))


def main():
    root = Path.cwd()
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"])
    documents = {}
    errors = []
    for name in tracked.split(b"\0"):
        if not name:
            continue
        path = root / os.fsdecode(name)
        rendered = subprocess.run(
            ["pandoc", "--from=gfm", "--to=html5", "--fail-if-warnings", str(path)],
            check=True, stdout=subprocess.PIPE, encoding="utf-8",
        )
        document = Document()
        document.feed(rendered.stdout)
        document.close()
        documents[path] = document

    for path, document in documents.items():
        source = path.relative_to(root)
        for note in sorted(document.unresolved_notes):
            errors.append(f"{source}: unresolved footnote {note}")
        for link in document.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = path
            if url.path:
                relative = unquote(url.path)
                base = root if relative.startswith("/") else path.parent
                target = (base / relative.lstrip("/")).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{source}: missing local target {link}")
            elif url.fragment and target in documents:
                if unquote(url.fragment) not in documents[target].anchors:
                    errors.append(f"{source}: missing anchor {link}")

    if errors:
        sys.exit("\n".join(errors))
    print(f"Validated {len(documents)} Markdown files.")


if __name__ == "__main__":
    main()
