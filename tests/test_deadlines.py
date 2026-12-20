import unittest

from ttpython_debugger.features.deadlines import (
    Deadlines, check_end_to_end, check_per_sq,
)
from ttpython_debugger.ingest import EndToEndRecord, SqRecord


def spec(e2e=100.0, per_sq=None):
    return Deadlines(workload="w", end_to_end_ms=e2e,
                     per_sq_ms=per_sq if per_sq is not None else {"a": 1.0})


def e2e(ms):
    return EndToEndRecord("w", "run", ms, None)


def sq(name, ms):
    return SqRecord(name, "dev", ms, "")


class EndToEndTests(unittest.TestCase):
    def test_flags_only_runs_over_budget(self):
        v = check_end_to_end([e2e(80), e2e(150)], spec())
        self.assertEqual(len(v), 1)
        self.assertEqual(v[0].overrun_ms, 50)

    def test_exactly_at_deadline_is_ok(self):
        self.assertEqual(check_end_to_end([e2e(100)], spec()), [])

    def test_no_deadline_declared(self):
        self.assertEqual(check_end_to_end([e2e(999)], spec(e2e=None)), [])


class PerSqTests(unittest.TestCase):
    def test_flags_violation(self):
        v = check_per_sq([sq("a", 1.5)], spec())
        self.assertEqual(len(v), 1)
        self.assertEqual(v[0].name, "a")

    def test_ignores_sq_without_deadline(self):
        self.assertEqual(check_per_sq([sq("other", 99)], spec()), [])

    def test_within_budget(self):
        self.assertEqual(check_per_sq([sq("a", 0.9)], spec()), [])


if __name__ == "__main__":
    unittest.main()
