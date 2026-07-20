"""Unit tests for the vision-merchandising marker: sales.py::totals()."""

import inspect
import unittest

from tests._loader import load_marker

totals = load_marker("sales", "sales.py").totals
EXPECTED = "vision-merchandising: always included"


class TestSales(unittest.TestCase):
    """Contract tests for the ``totals()`` marker function."""

    def test_totals_returns_marker(self):
        # Byte-exact oracle: the marker string is its own source of truth.
        self.assertEqual(totals(), EXPECTED)

    def test_totals_returns_str(self):
        self.assertIsInstance(totals(), str)

    def test_totals_non_empty(self):
        self.assertNotEqual(totals(), "")

    def test_totals_is_deterministic(self):
        # Idempotency: repeated calls return equal values (no hidden state).
        self.assertEqual(totals(), totals())

    def test_totals_zero_arg_signature(self):
        # Lock in the parameterless design.
        self.assertEqual(len(inspect.signature(totals).parameters), 0)


if __name__ == "__main__":
    unittest.main()
