import unittest

from src.model import (
    contract_event_pv,
    discounted_ramp_pv,
    rentosertib_peak_sales,
)
from src.clinical_probability import (
    beta_binomial_posterior,
    classify_program_outcome,
    estimate_transition_chain,
)


class CalculationUtilityTests(unittest.TestCase):
    def test_discounted_ramp_is_positive_and_discount_sensitive(self):
        low = discounted_ramp_pv(100, 0.2, 2030, 0.08, 2026)
        high = discounted_ramp_pv(100, 0.2, 2030, 0.15, 2026)
        self.assertGreater(low, high)
        self.assertGreater(high, 0)

    def test_patient_funnel_uses_supplied_run_inputs(self):
        result = rentosertib_peak_sales(
            {"global_ipf_patients": 1000},
            {"diagnosed_share": 0.5, "treatment_eligible_share": 0.4,
             "peak_treatment_penetration": 0.25, "net_annual_price_usd": 1000},
        )
        self.assertEqual(result["peak_treated_patients"], 50)
        self.assertEqual(result["peak_sales_usd_m"], 0.05)

    def test_contract_event_discounting_uses_explicit_run_inputs(self):
        result = contract_event_pv(
            {"valuation_treatment": "future_cash_flow", "event_status": "conditional",
             "cash_flow_usd_m": 100, "probability": 0.5, "expected_year": 2028},
            0.1, 2026, "base",
        )
        self.assertTrue(result["included"])
        self.assertAlmostEqual(result["pv_usd_m"], 100 * 0.5 / 1.1**2)

    def test_received_contract_cash_flow_is_not_future_value(self):
        result = contract_event_pv(
            {"valuation_treatment": "future_cash_flow", "event_status": "received",
             "cash_flow_usd_m": 50, "probability": 1, "expected_year": 2026},
            0.1, 2026, "base",
        )
        self.assertFalse(result["included"])
        self.assertEqual(result["pv_usd_m"], 0)


class ClinicalProbabilityUtilityTests(unittest.TestCase):
    def test_parent_prior_shrinks_sparse_subgroup(self):
        result = beta_binomial_posterior(1, 0, 0.30, 20)
        self.assertGreater(result["posterior_mean"], 0.30)
        self.assertLess(result["posterior_mean"], 1.0)
        self.assertAlmostEqual(result["posterior_mean"], (0.30 * 20 + 1) / 21)

    def test_transition_chain_multiplies_remaining_phases(self):
        result = estimate_transition_chain([
            {"transition_id": "II_to_III", "successes": 30, "failures": 70,
             "parent_mean": 0.30, "prior_strength": 50},
            {"transition_id": "III_to_filing", "successes": 60, "failures": 40,
             "parent_mean": 0.60, "prior_strength": 50},
        ])
        self.assertEqual(result["transition_count"], 2)
        self.assertAlmostEqual(
            result["remaining_transition_probability"],
            result["transitions"][0]["probability"] * result["transitions"][1]["probability"],
        )

    def test_endpoint_and_program_transition_are_separate(self):
        result = classify_program_outcome(False, True, None)
        self.assertEqual(result["endpoint_outcome_status"], "failure")
        self.assertEqual(result["program_transition_status"], "advanced")

    def test_unknown_is_not_failure(self):
        result = classify_program_outcome(None, None, "unknown")
        self.assertEqual(result["endpoint_outcome_status"], "unknown")
        self.assertEqual(result["program_transition_status"], "unknown")


if __name__ == "__main__":
    unittest.main()
