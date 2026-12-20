"""Small helpers shared by the log readers."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable


def iter_lines(path: Path) -> Iterable[str]:
    """Yield non-empty, stripped lines from a text file."""
    with Path(path).open() as f:
        for line in f:
            line = line.strip()
            if line:
                yield line
