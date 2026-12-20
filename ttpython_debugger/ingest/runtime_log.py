from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

from ._util import iter_lines


@dataclass
class EndToEndRecord:
    """One pipeline completion, as logged by a sink SQ."""
    workload: str
    run_label: str
    latency_ms: float
    predicted_ms: float | None


def read_runtime_log(path: Path) -> list[EndToEndRecord]:
    """Parse a runtime_log_*.jsonl file.

    Lines without a latency_ms field are skipped (tolerates metadata-only
    preambles or partial logs).
    """
    out: list[EndToEndRecord] = []
    for line in iter_lines(path):
        e = json.loads(line)
        if "latency_ms" not in e:
            continue
        out.append(EndToEndRecord(
            workload=e.get("workload", ""),
            run_label=e.get("run_label", ""),
            latency_ms=float(e["latency_ms"]),
            predicted_ms=(float(e["predicted_ms"])
                            if "predicted_ms" in e else None),
        ))
    return out

