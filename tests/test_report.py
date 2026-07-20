"""Unit tests for the vision-merchandising build marker: build/report.py::report().

``report()`` proves that vision-central's ``build/**`` .blitzyignore rule does
NOT leak into this sibling submodule (which also has a ``build/`` directory).
Its marker therefore ends with the shared non-leak suffix that gate G4 asserts.
"""

import inspect
import unittest

from tests._loader import load_marker

report = load_marker("report", "build/report.py").report
EXPECTED = "vision-merchandising/build: included (proves no cross-submodule leak)"
NON_LEAK_SUFFIX = "(proves no cross-submodule leak)"


class TestReport(unittest.TestCase):
    """Contract tests for the ``report()`` marker function."""

    def test_report_returns_marker(self):
        self.assertEqual(report(), EXPECTED)

    def test_report_returns_str(self):
        self.assertIsInstance(report(), str)

    def test_report_non_empty(self):
        self.assertNotEqual(report(), "")

    def test_report_is_deterministic(self):
        self.assertEqual(report(), report())

    def test_report_zero_arg_signature(self):
        self.assertEqual(len(inspect.signature(report).parameters), 0)

    def test_report_non_leak_suffix(self):
        # Non-leakage boundary (gate G4): a sibling build/ is still INCLUDED.
        self.assertTrue(report().endswith(NON_LEAK_SUFFIX))


if __name__ == "__main__":
    unittest.main()
