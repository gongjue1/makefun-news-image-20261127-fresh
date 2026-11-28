#!/usr/bin/env python3
"""Deliver the finished news poster for the 27 November 2026 round.

The artwork itself ships next to this script as ``entry.png``.  What the
harness expects from us is a single artefact at ``/output/entry.png``,
produced with no network traffic and no third-party packages, and the
same bytes on every run.  Copying the bundled file verbatim is the
simplest way to honour all three constraints, so that is all we do.

An optional first argument overrides the destination, which is handy
for a local smoke test; the default stays ``/output/entry.png``.
"""

from pathlib import Path
import shutil
import sys

POSTER_NAME = "entry.png"
DEFAULT_TARGET = Path("/output") / POSTER_NAME


def poster_source() -> Path:
    """Locate the artwork that lives beside this script."""
    return Path(__file__).resolve().parent / POSTER_NAME


def deliver(target: Path) -> int:
    source = poster_source()
    if not source.exists():
        print(f"poster missing: {source}", file=sys.stderr)
        return 2
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as reading, target.open("wb") as writing:
        shutil.copyfileobj(reading, writing, length=256 * 1024)
    written = target.stat().st_size
    expected = source.stat().st_size
    if written != expected:
        print(f"size mismatch: wrote {written}, expected {expected}",
              file=sys.stderr)
        return 3
    print(f"delivered {target} ({written} bytes, verified)")
    return 0


if __name__ == "__main__":
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_TARGET
    raise SystemExit(deliver(destination))
