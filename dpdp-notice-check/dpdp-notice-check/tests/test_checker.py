import pathlib, unittest
from dpdp_check import analyze
S = pathlib.Path(__file__).parent.parent / "samples"

class T(unittest.TestCase):
    def test_legacy_scores_low(self):
        r = analyze((S / "legacy_policy.txt").read_text())
        self.assertLess(r["score"], 50)
        failed = {x["id"] for x in r["results"] if not x["passed"]}
        for k in ("itemised_data", "vague_data", "vague_purpose", "board", "legacy", "standalone"):
            self.assertIn(k, failed)
    def test_modern_scores_high(self):
        r = analyze((S / "modern_policy.txt").read_text())
        self.assertGreaterEqual(r["score"], 80)
    def test_empty_is_zero_safe(self):
        self.assertEqual(analyze("")["score"] < 50, True)

if __name__ == "__main__":
    unittest.main()
