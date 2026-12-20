import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from ttpython_debugger.cli.__main__ import main
from ttpython_debugger.ingest import read_runtime_log, read_sq_timing

SPEC = "workload: w\nend_to_end_deadline_ms: 100.0\nper_sq_deadlines:\n  a: 1.0\n"


class IngestTests(unittest.TestCase):
    def test_readers_skip_blank_and_incomplete_lines(self):
        with tempfile.TemporaryDirectory() as d:
            rt = Path(d, "rt.jsonl")
            rt.write_text('{"latency_ms": 5}\n\n{"note": "no latency"}\n')
            sq = Path(d, "sq.jsonl")
            sq.write_text('{"sq_name": "a", "execution_ms": 1.5}\n{"sq_name": "b"}\n')
            self.assertEqual(len(read_runtime_log(rt)), 1)
            self.assertEqual(len(read_sq_timing(sq)), 1)


class CliJsonTests(unittest.TestCase):
    def test_json_output(self):
        with tempfile.TemporaryDirectory() as d:
            spec = Path(d, "spec.yaml")
            spec.write_text(SPEC)
            rt = Path(d, "rt.jsonl")
            rt.write_text('{"latency_ms": 80}\n{"latency_ms": 150}\n')
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                code = main(["deadlines", "--spec", str(spec),
                             "--runtime-log", str(rt), "--json"])
            self.assertEqual(code, 0)
            out = json.loads(buf.getvalue())
            self.assertEqual(out["end_to_end"]["runs"], 2)
            self.assertEqual(len(out["end_to_end"]["violations"]), 1)

    def test_no_inputs_returns_2(self):
        with tempfile.TemporaryDirectory() as d:
            spec = Path(d, "spec.yaml")
            spec.write_text(SPEC)
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                self.assertEqual(main(["deadlines", "--spec", str(spec)]), 2)


if __name__ == "__main__":
    unittest.main()
