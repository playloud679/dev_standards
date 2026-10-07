#!/usr/bin/env python3
"""
Sync Standards Utility
Synchronizes GOLDEN_STD.md and the project's declared addenda from the
canonical dev_standards repository, and detects locally modified copies.

A project declares an addendum by keeping a copy under addenda/ (or by naming
it with --addenda). Exit codes for --check: 0 up to date, 2 update available,
3 local copy modified, 4 local copy newer than canonical, 1 canonical source
unavailable.
"""

import argparse
import re
import sys
import urllib.request
from pathlib import Path

CANONICAL_RAW_BASE = "https://raw.githubusercontent.com/playloud679/dev_standards/refs/heads/main"
CANONICAL_ROOT = Path(__file__).resolve().parent.parent


def get_version_from_content(text: str) -> str | None:
    match = re.search(r"Specification Version:?[*\s`]*([0-9]+\.[0-9]+\.[0-9]+)", text)
    return match.group(1) if match else None


def fetch(rel_path: str) -> str | None:
    """Canonical file content: GitHub first, then this checkout of dev_standards."""
    try:
        req = urllib.request.Request(f"{CANONICAL_RAW_BASE}/{rel_path}", headers={"User-Agent": "dev_standards_sync/1.1"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            return resp.read().decode("utf-8")
    except Exception as exc:
        local = CANONICAL_ROOT / rel_path
        if local.is_file():
            print(f"Note: GitHub unavailable ({exc}); using local canonical {local}.")
            return local.read_text(encoding="utf-8")
        return None


def main():
    parser = argparse.ArgumentParser(description="Synchronize GOLDEN_STD.md and declared addenda across projects.")
    parser.add_argument("--check", action="store_true", help="Report whether local copies are current and unmodified")
    parser.add_argument("--target", type=str, default=".", help="Target directory (default: current directory)")
    parser.add_argument("--addenda", nargs="*", default=[], help="Extra addenda to install, e.g. STREAMLIT_SAAS.md")
    parser.add_argument("--force", action="store_true", help="Overwrite locally modified copies")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    names = {p.name for p in (target / "addenda").glob("*.md")} | set(args.addenda)
    files = ["GOLDEN_STD.md"] + [f"addenda/{n}" for n in sorted(names)]

    remote = {rel: fetch(rel) for rel in files}
    missing = [rel for rel, text in remote.items() if text is None]
    if missing:
        print(f"Error: canonical files unavailable: {', '.join(missing)}")
        sys.exit(1)

    local = {rel: (target / rel).read_text(encoding="utf-8") if (target / rel).is_file() else None for rel in files}
    local_v = get_version_from_content(local["GOLDEN_STD.md"] or "")
    remote_v = get_version_from_content(remote["GOLDEN_STD.md"])
    print(f"Target: {target}\nLocal version: {local_v or 'missing'}\nCanonical version: {remote_v}")

    def as_tuple(v):
        return tuple(int(x) for x in v.split(".")) if v else (0,)

    if as_tuple(local_v) > as_tuple(remote_v):
        print("LOCAL AHEAD: this edition is not published in dev_standards; publish it there instead of downgrading.")
        sys.exit(4)

    # Same version but different text means someone edited the local copy.
    modified = [rel for rel in files if local[rel] is not None and local_v == remote_v and local[rel] != remote[rel]]
    stale = [rel for rel in files if local[rel] != remote[rel] and rel not in modified]

    if args.check:
        for rel in modified:
            print(f"MODIFIED LOCALLY: {rel} (change dev_standards instead, then sync)")
        for rel in stale:
            print(f"UPDATE AVAILABLE: {rel}")
        if modified:
            sys.exit(3)
        if stale:
            sys.exit(2)
        print("Status: UP TO DATE")
        return

    if modified and not args.force:
        print("Refusing to overwrite locally modified copies (use --force): " + ", ".join(modified))
        sys.exit(3)
    for rel in stale + modified:
        dest = target / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(remote[rel], encoding="utf-8")
        print(f"Synchronized {rel}")
    if not stale and not modified:
        print("Already up to date.")


if __name__ == "__main__":
    main()
