"""Check selected Markdown documents for missing local inline targets."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote

LINK = re.compile(r'\[[^\]\n]*\]\(\s*(?:<([^>]+)>|([^\s()]+))(?:\s+["\'][^"\']*["\'])?\s*\)')


def links(source):
    fence = ""
    comment = False
    for number, line in enumerate(source.splitlines(), 1):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = ""
            continue
        if comment:
            _, end, line = line.partition("-->")
            if not end:
                continue
            comment = False
        if not re.match(r"^ {0,3}(`{3,}|~{3,})", line):
            line = re.sub(r"<!--.*?-->", "", line)
            line, start, _ = line.partition("<!--")
            comment = bool(start)
        match = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if match:
            fence = match[1]
            continue
        line = re.sub(r"\x60+[^\x60]*\x60+", "", line)
        for match in LINK.finditer(line):
            target = re.split(r"[?#]", match[1] or match[2], 1)[0]
            if target and not re.match(r"^(?:[a-zA-Z][\w+.-]*:|/)", target):
                yield number, unquote(target)


def local(root, base, name):
    path = Path(name)
    if path.anchor or "\\" in name or ":" in name or "\x00" in name:
        raise ValueError("Expected relative path")
    current = base
    for part in path.parts:
        current = (current / part).resolve()
        current.relative_to(root)
    return current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("files", nargs="+")
    args = parser.parse_args()
    counts = dict(present=0, missing=0, unknown=0)
    issues = []
    seen = set()
    try:
        root = args.root.resolve(strict=True)
        for name in args.files:
            doc = local(root, root, name)
            if doc.suffix.lower() not in {".md", ".markdown"} or not doc.is_file():
                parser.error("Expected a Markdown file inside the repository")
            if doc in seen:
                continue
            seen.add(doc)
            for number, target in links(doc.read_text(encoding="utf-8-sig")):
                try:
                    local(root, doc.parent, target).stat()
                    status = "present"
                except (FileNotFoundError, NotADirectoryError):
                    status = "missing"
                except (ValueError, OSError, RuntimeError):
                    status = "unknown"
                counts[status] += 1
                if status != "present":
                    issues.append(dict(file=name, line=number, target=target, status=status))
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(dict(counts=counts, issues=issues)))
    return int(bool(issues))


if __name__ == "__main__":
    raise SystemExit(main())
