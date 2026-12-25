"""Sync standalone skills into the local marketplace plugin."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"
TARGET = ROOT / "plugins" / "agent-harness" / "skills"


def files(base):
    return {p.relative_to(base): p.read_bytes() for p in base.rglob("*")
            if p.is_file() and p.suffix in {".md", ".yaml", ".py"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing")
    args = parser.parse_args()
    src = files(SOURCE)
    for name in ("project-init", "knowledge-maintenance", "knowledge-orchestrator"):
        if Path(name, "SKILL.md") not in src:
            parser.error(f"Missing skill: {name}")
    if not args.check:
        for path, content in src.items():
            dest = TARGET / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(content)
    dst = files(TARGET)
    diff = sorted(str(p) for p in src.keys() | dst.keys() if src.get(p) != dst.get(p))
    if diff:
        parser.error("Review differing skill files: " + ", ".join(diff))
    print(f"Verified {len(src)} skill files.")


if __name__ == "__main__":
    main()
