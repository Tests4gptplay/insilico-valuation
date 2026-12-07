#!/usr/bin/env python3
"""Evidence-led SOTP + rNPV model for InSilico Medicine (03696.HK).
All monetary inputs/outputs are USD millions unless otherwise stated.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
try:\n    from .clinical_probability import estimate_transition_chain\nexcept ImportError:  # direct execution: python src/model.py\n    from clinical_probability import estimate_transition_chain

ROOT = Path(__file__).resolve().parents[1]
RAMP = [0.10, 0.25, 0.45, 0.65, 0.80, 0.90, 1.00, 1.00, 0.90, 0.80]


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def discounted_ramp_pv(peak_sales: float, margin: float, launch_year: int, discount: float, valuation_year: int = 2026) -> float:
    pv = 0.0
    for i, ramp in enumerate(RAMP):
        t = max(1, launch_year + i - valuation_year)
        pv += peak_sales * ramp * margin / ((1.0 + discount) ** t)
    return pv


def rentosertib_peak_sales(market: dict, scenario: dict) -> dict:
    patients = scenario.get("global_ipf_patients", market["global_ipf_patients"])
    diagnosed = patients * scenario["diagnosed_share"]
    eligible = diagnosed * scenario["treatment_eligible_share"]
    treated = eligible * scenario["peak_treatment_penetration"]
    sales = treated * scenario["net_annual_price_usd"] / 1_000_000
    return {"global_ipf_patients": patients, "diagnosed_patients": diagnosed,
            "eligible_patients": eligible, "peak_treated_patients": treated,
            "net_annual_price_usd": scenario["net_annual_price_usd"],
            "peak_sales_usd_m": sales}


def asset_rnpv(asset: dict, discount: float, approval_probability: float, peak_sales: float | None = None,
               launch_year: int | None = None, margin: float | None = None) -> dict:
    clinical_probability_detail = None
    transition_chain = asset.get("clinical_transition_chain")
    if transition_chain:
        clinical_probability_detail = estimate_transition_chain(transition_chain)
        approval_probability = clinical_probability_detail["remaining_transition_probability"]
    peak = peak_sales if peak_sales is not None else asset["peak_sales_usd_m"]
    launch = launch_year if launch_year is not None else asset["launch_year"]
    fcf_margin = margin if margin is not None else asset["company_fcf_margin"]
    fcf_margin *= asset.get("retained_economic_share", 1.0)
    gross_pv = discounted_ramp_pv(peak, fcf_margin, launch, discount)
    # Future development spending is an avoidable investment option; the program may be discontinued.
    self_development_value = max(0.0, gross_pv * approval_probability - asset["future_cost_pv_usd_m"])
    # Licensing is modeled as an alternative realization path, not added on top of self-development value.
    license = asset.get("license_option")
    license_value = 0.0
    if license:
        license_value = (license["probability"] * license["upfront_usd_m"] /
                         ((1.0 + discount) ** license["years_to_license"]))
    return {"self_development_rnpv_usd_m": self_development_value,
            "risked_license_option_pv_usd_m": license_value,
            "selected_asset_value_usd_m": max(self_development_value, license_value),
            "approval_probability_used": approval_probability,
            "clinical_probability_detail": clinical_probability_detail}


def contract_event_pv(event: dict, discount: float, valuation_year: int, scenario: str) -> dict:
    """Discount one reviewed future contract cash-flow event."""
    if event.get("valuation_treatment") != "future_cash_flow":
        return {"included": False, "pv_usd_m": 0.0, "reason": "not designated as a future cash flow"}
    if event.get("event_status") in {"received", "recognized", "cancelled", "waived", "expired"}:
        return {"included": False, "pv_usd_m": 0.0, "reason": "historical or extinguished event"}

    override = event.get("scenario_overrides", {}).get(scenario, {})
    cash_flow = override.get("cash_flow_usd_m", event.get("cash_flow_usd_m"))
    probability = override.get("probability", event.get("probability"))
    expected_year = override.get("expected_year", event.get("expected_year"))
    if cash_flow is None or probability is None or expected_year is None:
        return {"included": False, "pv_usd_m": 0.0, "reason": "incomplete amount, probability, or timing"}
    if not 0.0 <= float(probability) <= 1.0:
        raise ValueError(f"Contract event {event.get('event_id')} has probability outside [0, 1]")
    t = max(0.0, float(expected_year) - float(valuation_year))
    pv = float(cash_flow) * float(probability) / ((1.0 + discount) ** t)
    return {"included": True, "pv_usd_m": pv, "cash_flow_usd_m": float(cash_flow),
            "probability": float(probability), "expected_year": float(expected_year),
            "discount_period_years": t}


def partnered_rights_value(contract_data: dict | None, legacy_assets: list, discount: float,
                            valuation_year: int, scenario: str) -> dict:
    """Use reviewed event schedules, replacing matched legacy PV rows by agreement name."""
    reviewed = []
    if contract_data:
        reviewed = [a for a in contract_data.get("agreements", [])
                    if a.get("review_status") == "reviewed"]
    reviewed_names = {a["agreement_name"] for a in reviewed}
    legacy_rows = []
    for row in legacy_assets:
        if row["name"] not in reviewed_names:
            legacy_rows.append({
                "agreement_name": row["name"],
                "legacy_pv_usd_m": row["future_milestone_pv_usd_m"] + row["future_royalty_pv_usd_m"]
            })
    legacy_pv = sum(row["legacy_pv_usd_m"] for row in legacy_rows)

    agreement_rows = []
    for agreement in reviewed:
        event_rows = []
        agreement_pv = 0.0
        for event in agreement.get("events", []):
            result = contract_event_pv(event, discount, valuation_year, scenario)
            event_rows.append({"event_id": event.get("event_id"), **result})
            agreement_pv += result["pv_usd_m"]
        agreement_rows.append({
            "agreement_id": agreement["agreement_id"],
            "agreement_name": agreement["agreement_name"],
            "events": event_rows,
            "pv_usd_m": agreement_pv
        })
    reviewed_pv = sum(row["pv_usd_m"] for row in agreement_rows)
    return {
        "legacy_unmatched_pv_usd_m": legacy_pv,
        "reviewed_contract_pv_usd_m": reviewed_pv,
        "total_pv_usd_m": legacy_pv + reviewed_pv,
        "replaced_legacy_agreements": sorted(reviewed_names),
        "legacy_rows_retained": legacy_rows,
        "reviewed_agreements": agreement_rows
    }


def compute(inputs: dict, assets: dict, contract_data: dict | None = None):
    fx, discount = inputs["fx_usd_hkd"], inputs["discount_rate"]
    sh = inputs["shares"]
    fd_shares = (sh["issued_m"] + sh["convertible_new_m"] + sh["options_issuable_m"] + sh["rsu_unissued_m"])
    cash = inputs["net_financial_assets"]
    net_financial_assets = (cash["cash_and_cash_management_usd_m"] - cash["bank_borrowings_usd_m"]
                            - cash["lease_liabilities_usd_m"] + cash["convertible_net_proceeds_usd_m"])
    results = {}
    valuation_year = int(str(inputs["valuation_date"])[:4])
    for name, sc in inputs["scenarios"].items():
        rs = inputs["rentosertib_scenarios"][name]
        market = rentosertib_peak_sales(assets["rentosertib_market"], rs)
        rento_asset = next(a for a in assets["clinical_assets"] if a["name"] == "Rentosertib")
        rento_detail = asset_rnpv(rento_asset, discount, rs["approval_probability"], market["peak_sales_usd_m"],
                                  rs["launch_year"], rs["fcf_margin"])
        rento = rento_detail["selected_asset_value_usd_m"]
        other_clinical = 0.0
        asset_values = {"Rentosertib": rento_detail}
        for asset in assets["clinical_assets"]:
            if asset["name"] == "Rentosertib":
                continue
            detail = asset_rnpv(asset, discount, asset["approval_probability"])
            other_clinical += detail["selected_asset_value_usd_m"]
            asset_values[asset["name"]] = detail
        partnered_detail = partnered_rights_value(contract_data, assets["partnered_assets"],
                                                        discount, valuation_year, name)
        partnered = partnered_detail["total_pv_usd_m"] * sc["partnered_multiplier"]
        pcc = inputs["pcc_portfolio"]
        if name == "bear":
            pcc_gross = pcc["unmodeled_program_count"] * pcc["bear_upfront_per_license_usd_m"] * pcc["bear_license_probability"]
            pcc_cost = pcc["bear_future_cost_pv_usd_m"]
        elif name == "base":
            pcc_gross = pcc["unmodeled_program_count"] * pcc["base_upfront_per_license_usd_m"] * pcc["base_license_probability"]
            pcc_cost = pcc["base_future_cost_pv_usd_m"]
        else:
            pcc_gross = pcc["unmodeled_program_count"] * pcc["bull_upfront_per_license_usd_m"] * pcc["bull_license_probability"]
            pcc_cost = pcc["bull_future_cost_pv_usd_m"]
        pcc_value = max(0.0, pcc_gross - pcc_cost) * sc["pcc_multiplier"]
        net_assets = net_financial_assets + sc["h2_net_cash_change_usd_m"]
        equity = net_assets + rento + other_clinical + partnered + pcc_value + sc["rd_franchise_usd_m"] + sc["ai_increment_usd_m"]
        results[name] = {
            "net_financial_assets_usd_m": net_assets,
            "rentosertib_market_build": market,
            "rentosertib_rnpv_usd_m": rento,
            "rentosertib_valuation_components": rento_detail,
            "other_clinical_rnpv_usd_m": other_clinical,
            "clinical_asset_values_usd_m": asset_values,
            "partnered_future_rights_pv_usd_m": partnered,\n            "partnered_contract_analysis": partnered_detail,
            "pcc_portfolio_net_value_usd_m": pcc_value,
            "rd_franchise_pv_usd_m": sc["rd_franchise_usd_m"],
            "ai_incremental_value_usd_m": sc["ai_increment_usd_m"],
            "equity_value_usd_m": equity,
            "fully_diluted_shares_m": fd_shares,
            "value_per_share_hkd": equity / fd_shares * fx
        }
    return {
        "valuation_date": inputs["valuation_date"], "fx_usd_hkd": fx, "discount_rate": discount,
        "net_financial_assets_before_h2_scenario_usd_m": net_financial_assets,
        "fully_diluted_shares_m": fd_shares,
        "share_count_reconciliation": {
            "issued_ex_treasury_m": sh["issued_m"], "convertible_new_m": sh["convertible_new_m"],
            "options_outstanding_m": sh["options_outstanding_m"], "options_issuable_m": sh["options_issuable_m"],
            "rsu_unissued_m": sh["rsu_unissued_m"],
            "treasury_shares_excluded_m": sh["treasury_shares_m"],
            "ungranted_post_ipo_option_pool_excluded_m": sh["ungranted_post_ipo_option_pool_m"]
        },
        "cash_reconciliation": {
            "cash_and_current_investments_usd_m": cash["cash_and_cash_management_usd_m"],
            "bank_borrowings_usd_m": cash["bank_borrowings_usd_m"],
            "lease_liabilities_usd_m": cash["lease_liabilities_usd_m"],
            "convertible_net_proceeds_usd_m": cash["convertible_net_proceeds_usd_m"],
            "h2_cash_change_base_usd_m": cash["h2_net_cash_change_usd_m"]
        },
        "partnered_asset_rows": assets["partnered_assets"],
        "scenarios": results
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", default=str(ROOT / "assumptions/base.json"))
    ap.add_argument("--assets", default=str(ROOT / "data/assets.json"))
    ap.add_argument("--contracts", default=str(ROOT / "research/contracts/findings/portfolio.json"))
    ap.add_argument("--out", default=str(ROOT / "reports/latest.json"))
    args = ap.parse_args()
    contract_path = Path(args.contracts)
    contract_data = load_json(contract_path) if contract_path.exists() else None
    result = compute(load_json(Path(args.inputs)), load_json(Path(args.assets)), contract_data)
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Valuation date: {result['valuation_date']}")
    print(f"Net financial assets before H2 scenario: ${result['net_financial_assets_before_h2_scenario_usd_m']:.1f}m")
    print(f"Fully diluted shares: {result['fully_diluted_shares_m']:.3f}m")
    for k, v in result["scenarios"].items():
        print(f"{k:>5}: equity ${v['equity_value_usd_m']:.1f}m | HK${v['value_per_share_hkd']:.2f}/share")
    print(f"Saved: {out}")

if __name__ == "__main__":
    main()
