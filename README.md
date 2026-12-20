# TickScope

A command-line debugger for distributed, time-sensitive applications built with
Cozaik/TTPython. It reads the JSONL logs produced by a real cluster run, compares
them with the deadlines you declared, and reports what went over budget.

## Status

| Feature          | Command          | State       |
|------------------|------------------|-------------|
| Deadline checks  | `deadlines`      | Implemented |
| Adaptation       | `adaptation`     | Planned     |
| Root cause       | `rootcause`      | Planned     |
| Counterfactuals  | `counterfactual` | Planned     |
| Energy           | `energy`         | Planned     |
| Global view      | `global-view`    | Planned     |

## Install

```bash
pip install -e .
```

Requires Python 3.8+ and PyYAML (installed automatically).

## Usage

```bash
python -m ttpython_debugger deadlines \
    --spec examples/deadlines/eval_etl.yaml \
    --runtime-log logs/runtime.jsonl \
    --sq-timing logs/sq.jsonl
```

After `pip install`, the same thing is available as `tickscope deadlines ...`.

Example output:

```
End-to-end deadline (eval_etl): 100.0 ms
  runs=2  violations=1 (50.0%)  p50=115.0ms  p95=150.0ms  max=150.0ms

Per-SQ deadlines:
  sq_name                        deadline   runs   viol    rate        p95
  senml_parse                       1.00ms      1      0    0.0%      0.80ms
  interpolation                     2.00ms      2      1   50.0%      2.40ms
  ...
```

Pass `--runtime-log`, `--sq-timing`, or both.

Add `--json` to get machine-readable output (handy for scripts and CI).

## Inputs

**Deadlines spec (YAML)**, see `examples/deadlines/eval_etl.yaml`:

```yaml
workload: eval_etl
end_to_end_deadline_ms: 100.0
per_sq_deadlines:
  senml_parse: 1.00
  interpolation: 2.00
```

**Runtime log (JSONL)**, one line per pipeline completion:
`{"workload": "eval_etl", "run_label": "smoke", "latency_ms": 80.0}`

**SQ timing log (JSONL)**, one line per SQ execution:
`{"sq_name": "senml_parse", "device": "edge0", "execution_ms": 0.8, "mode": "concurrent"}`

## Project layout

```
ttpython_debugger/
  cli/        command-line entry point, one module per subcommand
  ingest/     readers for the JSONL logs
  features/   one sub-package per debugger feature (only deadlines so far)
```

## Tests

```bash
python -m unittest discover -s tests
```

## License

MIT, see [LICENSE](LICENSE).
