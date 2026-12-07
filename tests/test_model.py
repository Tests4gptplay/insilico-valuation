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

    def test_draft_contract_findings_do_not_change_legacy_model(self):
        from src.model import partnered_rights_value
        draft = {"agreements": [{
            "agreement_id": "TEST.AGREEMENT",
            "agreement_name": self.assets["partnered_assets"][0]["name"],
            "review_status": "draft",
            "events": [{"event_id": "M1", "valuation_treatment": "future_cash_flow",
                        "event_status": "conditional", "expected_year": 2028,
                        "cash_flow_usd_m": 100.0, "probability": 0.5}]
        }]}
        detail = partnered_rights_value(draft, self.assets["partnered_assets"], 0.10, 2026, "base")
        self.assertEqual(detail["reviewed_contract_pv_usd_m"], 0.0)
        self.assertEqual(detail["replaced_legacy_agreements"], [])

    def test_reviewed_contract_event_is_probability_weighted_and_discounted(self):
        from src.model import partnered_rights_value
        name = self.assets["partnered_assets"][0]["name"]
        reviewed = {"agreements": [{
            "agreement_id": "TEST.AGREEMENT",
            "agreement_name": name,
            "review_status": "reviewed",
            "events": [{"event_id": "M1", "valuation_treatment": "future_cash_flow",
                        "event_status": "conditional", "expected_year": 2028,
                        "cash_flow_usd_m": 100.0, "probability": 0.5}]
        }]}
        detail = partnered_rights_value(reviewed, self.assets["partnered_assets"], 0.10, 2026, "base")
        self.assertAlmostEqual(detail["reviewed_contract_pv_usd_m"], 100.0 * 0.5 / 1.1**2)
        self.assertIn(name, detail["replaced_legacy_agreements"])

    def test_received_contract_event_is_not_counted_as_future_value(self):
        from src.model import contract_event_pv
        event = {"event_id": "UPFRONT", "valuation_treatment": "future_cash_flow",
                 "event_status": "received", "expected_year": 2026,
                 "cash_flow_usd_m": 50.0, "probability": 1.0}
        self.assertEqual(contract_event_pv(event, 0.10, 2026, "base")["pv_usd_m"], 0.0)

    def test_asset_rnpv_uses_explicit_remaining_transition_chain(self):
        from src.model import asset_rnpv
        asset = {
            "peak_sales_usd_m": 100.0, "launch_year": 2030,
            "company_fcf_margin": 0.2, "future_cost_pv_usd_m": 0.0,
            "clinical_transition_chain": [
                {"transition_id": "II_to_III", "successes": 30, "failures": 70,
                 "parent_mean": 0.30, "prior_strength": 50},
                {"transition_id": "III_to_approval", "successes": 60, "failures": 40,
                 "parent_mean": 0.60, "prior_strength": 50}
            ]
        }
        detail = asset_rnpv(asset, 0.12, 0.99)
        expected = detail["clinical_probability_detail"]["remaining_transition_probability"]
        self.assertAlmostEqual(detail["approval_probability_used"], expected)
        self.assertNotAlmostEqual(detail["approval_probability_used"], 0.99)

    def test_early_clinical_assets_have_separate_license_option_value(self):
        self.assertGreater(self.result['scenarios']['base']['other_clinical_rnpv_usd_m'], 0)

if __name__ == '__main__':
    unittest.main()
