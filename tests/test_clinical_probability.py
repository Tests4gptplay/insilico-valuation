import unittest

from src.clinical_probability import (
    beta_binomial_posterior,
    classify_program_outcome,
    estimate_transition_chain,
)


class ClinicalProbabilityTests(unittest.TestCase):
    def test_parent_prior_shrinks_sparse_subgroup(self):
        result = beta_binomial_posterior(
            successes=1, failures=0, parent_mean=0.30, prior_strength=20
        )
        self.assertGreater(result["posterior_mean"], 0.30)
        self.assertLess(result["posterior_mean"], 1.0)
        self.assertAlmostEqual(
            result["posterior_mean"],
            (0.30 * 20 + 1) / 21,
        )

    def test_transition_chain_only_multiplies_supplied_remaining_phases(self):
        chain = estimate_transition_chain([
            {"transition_id": "II_to_III", "successes": 30, "failures": 70,
             "parent_mean": 0.30, "prior_strength": 50},
            {"transition_id": "III_to_filing", "successes": 60, "failures": 40,
             "parent_mean": 0.60, "prior_strength": 50},
        ])
        self.assertEqual(chain["transition_count"], 2)
        self.assertAlmostEqual(
            chain["remaining_transition_probability"],
            chain["transitions"][0]["probability"] *
            chain["transitions"][1]["probability"],
        )

    def test_parent_reference_class_can_be_overridden(self):
        chain = estimate_transition_chain([
            {"transition_id": "II_to_III", "successes": 0, "failures": 0,
             "parent_mean": 0.25, "prior_strength": 10},
        ], parent_priors={"II_to_III": {"mean": 0.60, "strength": 20}})
        self.assertAlmostEqual(chain["transitions"][0]["probability"], 0.60)

    def test_endpoint_success_and_program_transition_are_independent(self):
        outcome = classify_program_outcome(
            primary_endpoint_success=False,
            phase_transition=True,
            discontinuation_reason=None,
        )
        self.assertEqual(outcome["endpoint_outcome_status"], "failure")
        self.assertEqual(outcome["program_transition_status"], "advanced")

    def test_unknown_outcome_is_not_classified_as_failure(self):
        outcome = classify_program_outcome(None, None, "unknown")
        self.assertEqual(outcome["endpoint_outcome_status"], "unknown")
        self.assertEqual(outcome["program_transition_status"], "unknown")

    def test_invalid_counts_are_rejected(self):
        with self.assertRaises(ValueError):
            beta_binomial_posterior(-1, 2, 0.3, 20)


if __name__ == "__main__":
    unittest.main()
