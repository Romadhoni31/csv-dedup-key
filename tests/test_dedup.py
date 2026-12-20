import tempfile
import unittest
from pathlib import Path
from dedup import find_duplicates, normalize_key


class DedupTest(unittest.TestCase):
    def test_normalize_and_duplicates(self):
        self.assertEqual(normalize_key("  Gudang-A!  "), "gudang-a")
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "items.csv"
            p.write_text("sku,qty\nSKU-01,5\nsku 01,7\nSKU-02,1\n", encoding="utf-8")
            res = find_duplicates(str(p), "sku")
            self.assertEqual(res["total_rows"], 3)
            self.assertEqual(len(res["duplicates"]), 1)


if __name__ == "__main__":
    unittest.main()
