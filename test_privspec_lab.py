import unittest
from fractions import Fraction
import privspec_lab as p


class TestPrivSpecCensus(unittest.TestCase):
    def test_implied_baseline(self):
        self.assertEqual(p.implied_baseline_if_same_cell(),
                         Fraction(882, 1000))

    def test_gap_closed_same_cell(self):
        # 6.5 / 11.8 = 55.08% khoang cach baseline 0.882 -> 1.0
        self.assertEqual(p.gap_closed(Fraction(882, 1000)),
                         Fraction(65, 118))

    def test_gap_closed_low_baseline(self):
        self.assertEqual(p.gap_closed(Fraction(70, 100)),
                         Fraction(65, 300))

    def test_up_to_mean_bound(self):
        self.assertEqual(p.up_to_mean_bound(4), Fraction(65, 40))
        self.assertEqual(p.up_to_mean_bound(2), Fraction(65, 20))

    def test_localization_error_cut(self):
        self.assertEqual(p.localization_error_cut(Fraction(50)),
                         Fraction(128, 500))
        self.assertEqual(p.localization_error_cut(Fraction(80)),
                         Fraction(128, 200))

    def test_max_localization_baseline(self):
        self.assertEqual(p.max_localization_baseline(), Fraction(872, 10))

    def test_attack_reduction(self):
        self.assertEqual(p.attack_reduction(), (Fraction(45), Fraction(65)))

    def test_rule_of_three(self):
        self.assertEqual(p.rule_of_three_upper_zero_failures(20),
                         Fraction(3, 20))
        self.assertEqual(p.rule_of_three_upper_zero_failures(1000),
                         Fraction(3, 1000))

    def test_triage_recall(self):
        # prevalence 10%, precision 90% -> recall 90%
        self.assertEqual(p.triage_recall(Fraction(90), Fraction(1, 10)),
                         Fraction(9, 10))
        # prevalence 50%, precision 80% -> recall 16%
        self.assertEqual(p.triage_recall(Fraction(80), Fraction(1, 2)),
                         Fraction(16, 100))

    def test_triage_infeasible_low_prevalence(self):
        # prevalence 5% thi precision 80% @ budget 10% bat kha thi
        self.assertGreater(p.triage_recall(Fraction(80), Fraction(5, 100)), 1)
        self.assertEqual(p.min_prevalence_for_precision(Fraction(80)),
                         Fraction(8, 100))
        self.assertEqual(p.min_prevalence_for_precision(Fraction(90)),
                         Fraction(9, 100))

    def test_auc_se_shrinks_with_n(self):
        se_small = p.auc_se_hanley_mcneil(0.947, 50, 50)
        se_big = p.auc_se_hanley_mcneil(0.947, 1000, 1000)
        self.assertGreater(se_small, se_big)
        self.assertAlmostEqual(se_big, 0.0052, places=3)

    def test_auc_granularity(self):
        self.assertEqual(p.auc_granularity(100, 100), Fraction(1, 10000))


if __name__ == "__main__":
    unittest.main()
