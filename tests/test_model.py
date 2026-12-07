import json
import unittest
from pathlib import Path
from src.model import compute

ROOT = Path(__file__).resolve().parents[1]

class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.inputs = json.loads((ROOT / 'assumptions/base.json').read_text())
        cls.assets = json.loads((ROOT / 'data/assets.json').read_text())
        cls.result = compute(cls.inputs, cls.assets)

    def test_fully_diluted_share_reconciliation(self):
        self.assertAlmostEqual(self.result['fully_diluted_shares_m'], 640.561946, places=6)

    def test_cash_reconciliation_includes_lease_and_convertible(self):
        self.assertAlmostEqual(self.result['net_financial_assets_before_h2_scenario_usd_m'], 866.762, places=3)

    def test_rentosertib_bottom_up_sales(self):
        market = self.result['scenarios']['base']['rentosertib_market_build']
        self.assertAlmostEqual(market['peak_sales_usd_m'], 734.564691, places=2)
        self.assertAlmostEqual(market['peak_treated_patients'], 44073, places=0)

    def test_partnered_unquantified_future_rights_not_invented(self):
        self.assertEqual(self.result['scenarios']['base']['partnered_future_rights_pv_usd_m'], 0)

    def test_early_clinical_assets_have_separate_license_option_value(self):
        self.assertGreater(self.result['scenarios']['base']['other_clinical_rnpv_usd_m'], 0)

if __name__ == '__main__':
    unittest.main()
