import subprocess
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path

from collateral import ledger
from threshold import check
from turnover import totals


class Examples(unittest.TestCase):
    def test_deposit_only_moves_money(self):
        rows = list(ledger('160'))
        self.assertEqual([r.combined for r in rows], [200] * 6)
        self.assertEqual([r.short_equity for r in rows], [100, 40, 40, 40, 40, 80])
        self.assertEqual([r.pending for r in rows], [0, 0, 40, 40, 40, 0])

    def test_price_jump_stops_before_deposit(self):
        last = list(ledger('220'))[-1]
        self.assertEqual(last.step, 'Before deposit')
        self.assertEqual((last.short_equity, last.pending, last.combined), (-5, 40, 200))

    def test_basis_points_and_denominators(self):
        self.assertEqual(totals(D('1.2'), 10, D(15), D(50)),
                         (12, D('1.5'), D('-0.3'), D('-0.15')))

    def test_cost_threshold_is_strict(self):
        # Zero spreads. 26 bp price premium + 5 bp adjustment = 31 bp costs.
        self.assertFalse(check(9974, 9974, 10000, 10000)[2])
        self.assertTrue(check(9973, 9973, 10000, 10000)[2])

    def test_reference_output(self):
        folder = Path(__file__).parent
        for name in ('transfer', 'threshold'):
            with self.subTest(script=name):
                output = subprocess.check_output([sys.executable, folder / (name + '.py')], text=True)
                self.assertEqual(output, (folder / (name + '.txt')).read_text())


if __name__ == '__main__':
    unittest.main()
