import unittest,json
from research_review import analyse,ROOT
class Tests(unittest.TestCase):
    def setUp(self):self.source=json.loads((ROOT/"data/published_results.json").read_text())
    def test_metrics(self):
        r=analyse(self.source)
        self.assertEqual(r["figure3_n"],280);self.assertAlmostEqual(r["figure3_accuracy"],203/280)
        self.assertEqual(len(r["league_comparisons"]),4)
        self.assertEqual(sum(x["same_winner"] for x in r["league_comparisons"]),1)
    def test_rank_bands(self):
        r=analyse(self.source)
        self.assertAlmostEqual(r["rank_bands"][0]["mean_signed_error"],-2.8)
        self.assertAlmostEqual(r["rank_bands"][-1]["mean_signed_error"],14.8)
        self.assertAlmostEqual(r["table_mean_signed_error"],(r["predicted_total"]-r["actual_total"])/20)
    def test_invalid(self):
        self.source["table_results"].pop()
        with self.assertRaises(ValueError):analyse(self.source)
    def test_class_counts(self):
        r=analyse(self.source)
        self.assertEqual(sum(x["support"] for x in r["figure3_classes"]),280)
        self.assertEqual(sum(x["predicted"] for x in r["figure3_classes"]),280)
        self.assertAlmostEqual(r["figure3_classes"][1]["recall"],62/79)
    def test_published_points(self):
        r=analyse(self.source)
        self.assertEqual(r["actual_total"],1030)
        self.assertEqual(r["predicted_total"],1136)
        self.assertAlmostEqual(r["table_rmse"],8.955445270895245)
        self.assertAlmostEqual(r["table_mae"],7.1)
    def test_matrix_structure(self):
        import csv
        with (ROOT/"data/evidence_matrix.csv").open() as f:rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),5)
        self.assertEqual(len({r["id"] for r in rows}),5)
        self.assertTrue(all(all(v.strip() for v in r.values()) for r in rows))
if __name__=="__main__":unittest.main()
