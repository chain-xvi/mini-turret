import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "site"))
import budget


class Basket(unittest.TestCase):
    def setUp(self):
        self.data = (budget.ROOT / "parts.csv").read_text()

    def modified(self, data):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "parts.csv"
            path.write_text(data)
            return budget.check(path)[1]

    def test_snapshot(self):
        self.assertEqual(budget.check()[1], 1990)

    def test_limit(self):
        self.assertEqual(self.modified(self.data.replace("4.50,", "4.60,")), 2000)
        with self.assertRaisesRegex(ValueError, "exceeds"):
            self.modified(self.data.replace("4.50,", "4.61,"))

    def test_invalid(self):
        for bad in ["0,4.50", "-1,4.50", "1,NaN", "1,4.501", "1,0.00"]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                self.modified(self.data.replace("1,4.50", bad))

    def test_missing(self):
        with self.assertRaises(ValueError):
            self.modified(self.data.split("001242")[0])
