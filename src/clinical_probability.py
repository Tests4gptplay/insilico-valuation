"""Evidence-based clinical probability estimation utilities.

This module keeps clinical trial endpoint outcomes separate from program
phase-transition outcomes. It intentionally does not convert qualitative
Clinical Signal Profile fields into arbitrary probability multipliers.
"""
from __future__ import annotations

from math import sqrt
from typing import Any


def beta_binomial_posterior(
    successes: int,
    failures: int,
    parent_mean: float,
    prior_strength: float,
) -> dict[str, float]:
    """Return a Beta-Binomial posterior using a parent-class prior.

    parent_mean is the posterior mean of the broader reference class.
    prior_strength is the effective prior sample size and should be calibrated
    from between-cohort heterogeneity, not chosen to force a desired result.
    """
    if successes < 0 or failures < 0:
        raise ValueError("successes and failures must be non-negative")
    if not 0.0 < parent_mean < 1.0:
        raise ValueError("parent_mean must be strictly between 0 and 1")
    if prior_strength <= 0:
        raise ValueError("prior_strength must be positive")

    alpha_prior = parent_mean * prior_strength
    beta_prior = (1.0 - parent_mean) * prior_strength
    alpha_post = alpha_prior + successes
    beta_post = beta_prior + failures
    total = alpha_post + beta_post
    mean = alpha_post / total
    variance = alpha_post * beta_post / (total * total * (total + 1.0))
    # A transparent normal approximation is provided for quick diagnostics.
    # Production reporting should use exact Beta quantiles when available.
    margin = 1.96 * sqrt(variance)
    return {
        "alpha_prior": alpha_prior,
        "beta_prior": beta_prior,
        "alpha_posterior": alpha_post,
        "beta_posterior": beta_post,
        "posterior_mean": mean,
        "posterior_variance": variance,
        "approx_95_lower": max(0.0, mean - margin),
        "approx_95_upper": min(1.0, mean + margin),
        "observed_successes": float(successes),
        "observed_failures": float(failures),
        "prior_effective_sample_size": float(prior_strength),
    }


def estimate_transition_chain(
    transitions: list[dict[str, Any]],
    parent_priors: dict[str, dict[str, float]] | None = None,
) -> dict[str, Any]:
    """Estimate conditional transition rates and cumulative future success.

    Each transition requires transition_id, successes, failures, parent_mean,
    and prior_strength. A matching parent_priors entry may supply the parent
    posterior mean and calibrated prior strength. Only transitions supplied
    by the caller are multiplied; already-completed phases are excluded.
    """
    parent_priors = parent_priors or {}
    rows = []
    cumulative = 1.0
    for item in transitions:
        transition_id = item["transition_id"]
        parent = parent_priors.get(transition_id, {})
        parent_mean = float(parent.get("mean", item["parent_mean"]))
        prior_strength = float(parent.get("strength", item["prior_strength"]))
        estimate = beta_binomial_posterior(
            int(item["successes"]),
            int(item["failures"]),
            parent_mean,
            prior_strength,
        )
        probability = estimate["posterior_mean"]
        cumulative *= probability
        rows.append({
            "transition_id": transition_id,
            "probability": probability,
            "posterior": estimate,
            "cohort_id": item.get("cohort_id"),
            "outcome_definition": item.get("outcome_definition", "program_phase_transition"),
        })
    return {
        "remaining_transition_probability": cumulative,
        "transitions": rows,
        "transition_count": len(rows),
        "method": "hierarchical_beta_binomial_parent_prior",
    }


def classify_program_outcome(
    primary_endpoint_success: bool | None,
    phase_transition: bool | None,
    discontinuation_reason: str | None = None,
) -> dict[str, Any]:
    """Preserve endpoint and administrative program outcomes independently."""
    allowed_reasons = {
        "efficacy", "safety", "commercial", "financing", "strategic",
        "operational", "regulatory", "unknown", None,
    }
    if discontinuation_reason not in allowed_reasons:
        raise ValueError(f"Unsupported discontinuation reason: {discontinuation_reason}")
    return {
        "primary_endpoint_success": primary_endpoint_success,
        "program_phase_transition": phase_transition,
        "discontinuation_reason": discontinuation_reason,
        "endpoint_outcome_status": (
            "success" if primary_endpoint_success is True else
            "failure" if primary_endpoint_success is False else "unknown"
        ),
        "program_transition_status": (
            "advanced" if phase_transition is True else
            "did_not_advance" if phase_transition is False else "unknown"
        ),
    }
