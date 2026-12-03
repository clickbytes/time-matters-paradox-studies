"""Regression check for the signed contrasts, inclusive limits and saved table."""
import unittest

from analysis import opera_lvd_timing as timing


class OperaLvdTiming(unittest.TestCase):
    def test_published_rows_and_decisions(self):
        table = timing.generate()
        self.assertEqual(timing.TABLE.read_text(encoding="utf-8"), table)
        # Work independently in tenths of ns using the two published 2011 delays.
        hardware = 410686 - 409941
        observed = 10 * (667 - 567)
        muon_limit = 3 * 10 * (5 + 16)
        local_limit = muon_limit + 3 * (5 + 3)
        self.assertIn(f"**H = {hardware / 10:+g} ns**", table)
        self.assertIn(f"**D = {observed / 10:+g} ns**", table)
        self.assertIn(f"| OPERA fibre delay | {hardware / 10:g} | "
                      f"{(observed - hardware) / 10:+g} | {local_limit / 10:g} | Pass |", table)
        self.assertIn(f"| CERN neutrino propagation only | 0 | "
                      f"{observed / 10:+g} | {muon_limit / 10:g} | Fail |", table)
        self.assertIn(f"**{(observed - muon_limit) / 10:+g} ns**", table)
