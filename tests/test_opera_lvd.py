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

    def test_lvd_endpoint_reference_check(self):
        # Independent arithmetic for the published end-2011 and May 2012 residuals.
        endpoint = 31 - 9
        error_sum = 53 + 80 + 6 + 32
        limit = 3 * error_sum
        self.assertIn(f"**E = {endpoint / 10:+g} ns**", timing.generate())
        self.assertIn(f"**{limit / 10:g} ns**", timing.generate())
        self.assertIn(f"| +37 ns endpoint shift | 37 | {(endpoint - 370) / 10:+g} | "
                      f"{limit / 10:g} | Pass |", timing.generate())
        self.assertIn("cannot exclude a temporary LVD shift confined to January–March", timing.generate())
