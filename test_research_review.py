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
if __name__=="__main__":unittest.main()
