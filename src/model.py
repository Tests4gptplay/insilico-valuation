#!/usr/bin/env python3
"""Event-based SOTP/rNPV calculation toolkit. All monetary amounts are USD millions."""
from __future__ import annotations
import argparse, json
from datetime import date
from pathlib import Path
try:
    from .clinical_probability import estimate_transition_chain
except ImportError:
    from clinical_probability import estimate_transition_chain

TERMINAL_STATES = {"cancelled", "waived", "expired", "extinguished"}
RECEIVED_STATES = {"received", "fully_received"}


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def patient_funnel_peak_sales(segments: list[dict]) -> dict:
    rows, total = [], 0.0
    for seg in segments:
        keys = ("segment_id", "population", "diagnosed_share", "eligible_share",
                "peak_penetration", "net_annual_price_usd")
        missing = [k for k in keys if seg.get(k) is None]
        if missing:
            raise ValueError(f"Patient segment {seg.get('segment_id')} missing {missing}")
        pop = float(seg["population"])
        rates = [float(seg[k]) for k in ("diagnosed_share", "eligible_share", "peak_penetration")]
        if seg.get("retained_commercial_share") is None:
            raise ValueError(f"Patient segment {seg.get('segment_id')} requires retained_commercial_share")
        retained = float(seg["retained_commercial_share"])
        if pop < 0 or any(not 0 <= x <= 1 for x in rates + [retained]):
            raise ValueError("Population must be non-negative; funnel and retained-share rates must be in [0, 1]")
        diagnosed = pop * rates[0]
        eligible = diagnosed * rates[1]
        treated = eligible * rates[2]
        sales = treated * float(seg["net_annual_price_usd"]) * retained / 1_000_000
        rows.append({"segment_id": seg["segment_id"], "diagnosed_patients": diagnosed,
                     "eligible_patients": eligible, "peak_treated_patients": treated,
                     "retained_commercial_share": retained, "peak_net_sales_usd_m": sales})
        total += sales
    return {"segments": rows, "peak_net_sales_usd_m": total}


def _years(as_of: str, event_date: str | None, event_year: float | None) -> float:
    start = date.fromisoformat(as_of)
    if event_date:
        return max(0.0, (date.fromisoformat(event_date) - start).days / 365.25)
    if event_year is not None:
        return max(0.0, float(event_year) - start.year)
    raise ValueError("Cash-flow event needs event_date or event_year")


def _pv(amount: float, probability: float, rate: float, years: float) -> float:
    if rate <= -1 or not 0 <= probability <= 1:
        raise ValueError("Discount rate must exceed -100% and probability must be in [0, 1]")
    return amount * probability / (1 + rate) ** years


def _event_pv(event: dict, scenario: str, rate: float, as_of: str) -> dict:
    state, cash = event.get("contract_state", "conditional"), event.get("cash_state", "not_received")
    if state in TERMINAL_STATES or cash in RECEIVED_STATES:
        return {"status": "historical_or_extinguished", "included": False,
                "pv_usd_m": 0.0, "pv_low_usd_m": 0.0, "pv_high_usd_m": 0.0}
    override = event.get("scenarios", {}).get(scenario, {})
    amount = override.get("net_cash_flow_usd_m", event.get("net_cash_flow_usd_m"))
    amount_low = override.get("net_cash_flow_low_usd_m", event.get("net_cash_flow_low_usd_m", amount))
    amount_high = override.get("net_cash_flow_high_usd_m", event.get("net_cash_flow_high_usd_m", amount))
    default_p = 1.0 if state == "earned" else None
    probability = override.get("event_probability", event.get("event_probability", default_p))
    p_low = override.get("event_probability_low", event.get("event_probability_low", probability))
    p_high = override.get("event_probability_high", event.get("event_probability_high", probability))
    collection = override.get("collection_probability", event.get("collection_probability"))
    if collection is None:
        collection = None if state == "earned" and cash not in RECEIVED_STATES else 1.0
    when = override.get("event_date", event.get("event_date"))
    year = override.get("event_year", event.get("event_year"))
    missing = [k for k, v in (("net_cash_flow_usd_m", amount), ("event_probability", probability),
                               ("collection_probability", collection), ("event_date_or_year", when or year)) if v is None]
    if when is None and year is None:
        return {"status": "unresolved", "included": False, "pv_usd_m": None,
                "pv_low_usd_m": None, "pv_high_usd_m": None, "missing": missing,
                "event_id": event.get("event_id"), "economic_right_id": event.get("economic_right_id")}
    t = _years(as_of, when, year)
    event_rate = override.get("discount_rate")
    if event_rate is None:
        event_rate = event.get("discount_rate")
    event_rate = float(rate if event_rate is None else event_rate)
    for label, value in (("event_probability", probability), ("collection_probability", collection),
                         ("event_probability_low", p_low), ("event_probability_high", p_high)):
        if value is not None and not 0 <= float(value) <= 1:
            raise ValueError(f"{label} must be in [0, 1]")
    low = high = None
    if all(x is not None for x in (amount_low, amount_high, p_low, p_high, collection)):
        values = [float(a) * float(p) * float(collection)
                  for a in (amount_low, amount_high) for p in (p_low, p_high)]
        low, high = min(values) / (1 + event_rate) ** t, max(values) / (1 + event_rate) ** t
    if missing:
        return {"status": "unresolved", "included": False, "pv_usd_m": None,
                "pv_low_usd_m": low, "pv_high_usd_m": high, "missing": missing,
                "event_id": event.get("event_id"), "economic_right_id": event.get("economic_right_id"),
                "years_from_valuation": t}
    joint = float(probability) * float(collection)
    value = _pv(float(amount), joint, event_rate, t)
    return {"status": "valued", "included": True, "pv_usd_m": value,
            "pv_low_usd_m": value if low is None else low,
            "pv_high_usd_m": value if high is None else high,
            "net_cash_flow_usd_m": float(amount), "event_probability": float(probability),
            "collection_probability": float(collection), "joint_probability": joint,
            "years_from_valuation": t, "discount_rate": event_rate,
            "contract_state": state, "accounting_state": event.get("accounting_state", "unknown"),
            "cash_state": cash, "event_id": event.get("event_id"),
            "economic_right_id": event.get("economic_right_id")}


def value_event_schedule(events: list[dict], rate: float, as_of: str, scenario: str = "base") -> dict:
    rows, unresolved = [], []
    total = low = high = 0.0
    for event in events:
        if not event.get("event_id"):
            raise ValueError("Every cash-flow event requires a unique event_id")
        row = _event_pv(event, scenario, rate, as_of)
        rows.append(row)
        if row["status"] == "unresolved":
            unresolved.append(row)
        elif row["included"]:
            total += row["pv_usd_m"]
        if row.get("pv_low_usd_m") is not None:
            low += row["pv_low_usd_m"]
        if row.get("pv_high_usd_m") is not None:
            high += row["pv_high_usd_m"]
    return {"pv_usd_m": total, "pv_low_usd_m": low, "pv_high_usd_m": high,
            "events": rows, "unresolved_events": unresolved,
            "unresolved_count": len(unresolved), "complete": not unresolved}


def _success_probability(asset: dict) -> tuple[float, dict | None]:
    chain = asset.get("remaining_transition_chain")
    if chain is not None:
        detail = estimate_transition_chain(chain, asset.get("parent_priors")) if chain else {
            "remaining_transition_probability": 1.0, "transition_count": 0, "transitions": []}
        return float(detail["remaining_transition_probability"]), detail
    p = asset.get("remaining_success_probability")
    if p is None or not 0 <= float(p) <= 1:
        raise ValueError(f"Asset {asset.get('asset_id')} needs a valid remaining success probability or transition chain")
    return float(p), None


def value_cost_schedule(costs: list[dict], rate: float, as_of: str, scenario: str = "base") -> dict:
    rows, unresolved, total = [], [], 0.0
    for cost in costs:
        if not cost.get("cost_id"):
            raise ValueError("Every cost schedule entry requires a unique cost_id")
        over = cost.get("scenarios", {}).get(scenario, {})
        amount = over.get("net_cost_usd_m", cost.get("net_cost_usd_m"))
        probability = over.get("incurrence_probability", cost.get("incurrence_probability"))
        when = over.get("event_date", cost.get("event_date"))
        year = over.get("event_year", cost.get("event_year"))
        if amount is None or probability is None or not (when or year):
            unresolved.append({"cost_id": cost["cost_id"], "status": "unresolved_cost_schedule"})
            continue
        t = _years(as_of, when, year)
        r = over.get("discount_rate", cost.get("discount_rate"))
        r = float(rate if r is None else r)
        value = _pv(-abs(float(amount)), float(probability), r, t)
        rows.append({"cost_id": cost["cost_id"], "pv_usd_m": value, "years_from_valuation": t, "discount_rate": r})
        total += value
    return {"pv_usd_m": total, "costs": rows, "unresolved_costs": unresolved,
            "unresolved_count": len(unresolved), "complete": not unresolved}


def value_clinical_asset(asset: dict, rate: float, as_of: str, scenario: str = "base") -> dict:
    p_success, p_detail = _success_probability(asset)
    commercial_events = []
    for source in asset.get("commercial_cash_flows", []):
        event = dict(source)
        p = float(event.get("event_probability", 1.0))
        basis = event.get("probability_basis", "conditional_on_approval")
        if basis == "conditional_on_approval":
            event["event_probability"] = p_success * p
        elif basis == "joint_from_valuation_date":
            event["event_probability"] = p
        else:
            raise ValueError(f"Unsupported probability_basis: {basis}")
        event.setdefault("collection_probability", 1.0)
        commercial_events.append(event)
    commercial = value_event_schedule(commercial_events, rate, as_of, scenario)
    cost_rows, unresolved_costs, cost_pv = [], [], 0.0
    for cost in asset.get("development_costs", []):
        if not cost.get("cost_id"):
            raise ValueError(f"Every development cost for {asset.get('asset_id')} needs a cost_id")
        over = cost.get("scenarios", {}).get(scenario, {})
        amount = over.get("net_cost_usd_m", cost.get("net_cost_usd_m"))
        probability = over.get("incurrence_probability", cost.get("incurrence_probability"))
        when = over.get("event_date", cost.get("event_date"))
        year = over.get("event_year", cost.get("event_year"))
        if amount is None or probability is None or not (when or year):
            unresolved_costs.append(cost["cost_id"])
            continue
        t = _years(as_of, when, year)
        r = over.get("discount_rate", cost.get("discount_rate"))
        r = float(rate if r is None else r)
        value = _pv(-abs(float(amount)), float(probability), r, t)
        cost_rows.append({"cost_id": cost["cost_id"], "pv_usd_m": value})
        cost_pv += value
    self_value = commercial["pv_usd_m"] + cost_pv
    self_low, self_high = commercial["pv_low_usd_m"] + cost_pv, commercial["pv_high_usd_m"] + cost_pv
    license_detail = None
    selected, selected_low, selected_high = self_value, self_low, self_high
    if asset.get("license_path"):
        path = asset["license_path"]
        lic_events = value_event_schedule(path.get("cash_flows", []), rate, as_of, scenario)
        lic_costs = value_cost_schedule(path.get("costs", []), rate, as_of, scenario)
        lic_value = lic_events["pv_usd_m"] + lic_costs["pv_usd_m"]
        license_detail = {"value_usd_m": lic_value, "value_low_usd_m": lic_events["pv_low_usd_m"] + lic_costs["pv_usd_m"],
                          "value_high_usd_m": lic_events["pv_high_usd_m"] + lic_costs["pv_usd_m"],
                          "cash_flows": lic_events, "costs": lic_costs}
        if not asset.get("realization_paths_mutually_exclusive", False):
            raise ValueError(f"Asset {asset.get('asset_id')} must explicitly mark self-development and license paths mutually exclusive")
        if lic_value > self_value:
            selected, selected_low, selected_high = lic_value, license_detail["value_low_usd_m"], license_detail["value_high_usd_m"]
    scope_unknown = not commercial_events and not asset.get("license_path") and asset.get("asset_value_scope") not in {
        "partnered_rights_only", "no_retained_economic_rights"}
    unresolved = bool(scope_unknown or commercial["unresolved_count"] or unresolved_costs or
                      (license_detail and (license_detail["cash_flows"]["unresolved_count"] or license_detail["costs"]["unresolved_count"])))
    return {"asset_id": asset.get("asset_id"), "asset_name": asset.get("asset_name"),
            "remaining_success_probability": p_success, "probability_detail": p_detail,
            "self_development": {"commercial_cash_flows": commercial, "development_costs": cost_rows,
                                 "unresolved_costs": unresolved_costs, "value_usd_m": self_value},
            "license_path": license_detail, "selected_value_usd_m": selected,
            "selected_value_low_usd_m": selected_low, "selected_value_high_usd_m": selected_high,
            "unresolved": unresolved}


def value_discovery_portfolio(programs: list[dict], rate: float, as_of: str, scenario: str = "base") -> dict:
    rows, unresolved, seen = [], [], set()
    total = low = high = 0.0
    for program in programs:
        pid = program.get("program_id")
        if not pid or pid in seen:
            raise ValueError("Every discovery program requires a unique program_id")
        seen.add(pid)
        events = value_event_schedule(program.get("retained_economic_events", []), rate, as_of, scenario)
        costs = value_cost_schedule(program.get("remaining_program_costs", []), rate, as_of, scenario)
        value = events["pv_usd_m"] + costs["pv_usd_m"]
        total += value
        low += events["pv_low_usd_m"] + costs["pv_usd_m"]
        high += events["pv_high_usd_m"] + costs["pv_usd_m"]
        rows.append({"program_id": pid, "program_name": program.get("program_name"), "stage": program.get("stage"),
                     "value_usd_m": value, "economic_events": events, "remaining_costs": costs})
        if (not events["complete"] or not costs["complete"] or
            (not program.get("retained_economic_events") and not program.get("remaining_program_costs") and
             program.get("economic_status") != "no_retained_economic_rights")):
            unresolved.append(pid)
    return {"pv_usd_m": total, "pv_low_usd_m": low, "pv_high_usd_m": high,
            "programs": rows, "program_count": len(rows), "unresolved_program_ids": unresolved,
            "complete": not unresolved}


def value_future_collaboration_engine(engine: dict, rate: float, as_of: str, scenario: str = "base",
                                      existing_program_ids: set[str] | None = None) -> dict:
    existing_program_ids = existing_program_ids or set()
    rows, unresolved = [], []
    total = low = high = 0.0
    for cohort in engine.get("cohorts", []):
        cid = cohort.get("cohort_id")
        overlap = set(cohort.get("program_ids", [])) & existing_program_ids
        if overlap:
            raise ValueError(f"Future cohort overlaps current programs: {sorted(overlap)}")
        count, conversion = cohort.get("new_program_count"), cohort.get("deal_conversion_probability")
        if count is None or conversion is None:
            unresolved.append({"cohort_id": cid, "reason": "missing_count_or_conversion_probability"})
            continue
        if count < 0 or not 0 <= conversion <= 1:
            raise ValueError("Cohort count must be non-negative and deal conversion probability in [0, 1]")
        events = []
        for source in cohort.get("per_deal_events", []):
            event = dict(source)
            if event.get("event_probability") is not None:
                event["event_probability"] = float(event["event_probability"]) * float(conversion)
            for key in ("net_cash_flow_usd_m", "net_cash_flow_low_usd_m", "net_cash_flow_high_usd_m"):
                if event.get(key) is not None:
                    event[key] = float(event[key]) * float(count)
            for key in ("event_probability_low", "event_probability_high"):
                if event.get(key) is not None:
                    event[key] = float(event[key]) * float(conversion)
            event["scenarios"] = dict(event.get("scenarios", {}))
            for over in event["scenarios"].values():
                for key in ("net_cash_flow_usd_m", "net_cash_flow_low_usd_m", "net_cash_flow_high_usd_m"):
                    if over.get(key) is not None:
                        over[key] *= float(count)
                if over.get("event_probability") is not None:
                    over["event_probability"] *= float(conversion)
                for key in ("event_probability_low", "event_probability_high"):
                    if over.get(key) is not None:
                        over[key] *= float(conversion)
            events.append(event)
        event_value = value_event_schedule(events, rate, as_of, scenario)
        costs = []
        for source in cohort.get("cohort_costs", []):
            cost = dict(source)
            if cost.get("net_cost_usd_m") is not None:
                cost["net_cost_usd_m"] *= float(count)
            cost["scenarios"] = dict(cost.get("scenarios", {}))
            for over in cost["scenarios"].values():
                if over.get("net_cost_usd_m") is not None:
                    over["net_cost_usd_m"] *= float(count)
            costs.append(cost)
        cost_value = value_cost_schedule(costs, rate, as_of, scenario)
        value = event_value["pv_usd_m"] + cost_value["pv_usd_m"]
        total += value
        low += event_value["pv_low_usd_m"] + cost_value["pv_usd_m"]
        high += event_value["pv_high_usd_m"] + cost_value["pv_usd_m"]
        rows.append({"cohort_id": cid, "new_program_count": count, "deal_conversion_probability": conversion,
                     "economic_events": event_value, "cohort_costs": cost_value, "value_usd_m": value})
        if not event_value["complete"] or not cost_value["complete"]:
            unresolved.append({"cohort_id": cid, "reason": "incomplete_event_or_cost_schedule"})
    return {"pv_usd_m": total, "pv_low_usd_m": low, "pv_high_usd_m": high,
            "cohorts": rows, "unresolved_cohorts": unresolved, "complete": not unresolved}


def diluted_share_count(shares: dict, equity_usd_m: float, fx: float) -> dict:
    issued = float(shares["issued_m"])
    if issued <= 0:
        raise ValueError("issued_m must be positive")
    treatment = shares["convertible_treatment"]
    if treatment not in {"none", "debt", "if_converted"}:
        raise ValueError("convertible_treatment must be none, debt, or if_converted")
    convertibles = float(shares.get("convertible_shares_if_converted_m", 0.0))
    if treatment != "if_converted" and convertibles:
        raise ValueError("Convertible shares require convertible_treatment=if_converted")
    if treatment == "if_converted" and convertibles <= 0:
        raise ValueError("if_converted treatment requires positive convertible share count")
    rsu = float(shares["rsu_shares_m"])
    options = shares["options"]
    base = issued + convertibles + rsu
    price = max(0.0, equity_usd_m * fx / base)
    incremental = 0.0
    for _ in range(100):
        incremental = sum(float(o["shares_m"]) * max(0.0, 1.0 - float(o["strike_hkd"]) / max(price, 1e-12))
                          for o in options)
        next_price = max(0.0, equity_usd_m * fx / (base + incremental))
        if abs(next_price - price) < 1e-10:
            price = next_price
            break
        price = next_price
    return {"issued_m": issued, "convertible_shares_if_converted_m": convertibles,
            "rsu_shares_m": rsu, "option_incremental_shares_m": incremental,
            "fully_diluted_shares_m": base + incremental, "model_implied_price_hkd": price,
            "option_method": "treasury_stock_method_at_model_implied_price"}


def net_financial_assets_value(bridge: dict) -> dict:
    rows, total = [], 0.0
    for item in bridge.get("items", []):
        amount, direction = item.get("amount_usd_m"), item.get("direction")
        if amount is None:
            rows.append({"item": item.get("name"), "status": "unresolved"})
            continue
        if direction not in {"asset", "liability"}:
            raise ValueError(f"Financial bridge item {item.get('name')} needs direction asset/liability")
        signed = float(amount) * (1 if direction == "asset" else -1)
        total += signed
        rows.append({"item": item.get("name"), "status": "valued", "signed_amount_usd_m": signed,
                     "classification": item.get("classification")})
    treatment, wc = bridge.get("working_capital_treatment"), bridge.get("surplus_or_deficit_working_capital_usd_m")
    wc_unresolved = False
    if treatment in {"included_in_items", "no_separate_adjustment"}:
        wc = 0.0
    elif treatment == "separate_adjustment" and wc is not None:
        wc = float(wc)
    else:
        wc, wc_unresolved = 0.0, True
    total += wc
    unresolved = [x for x in rows if x["status"] == "unresolved"]
    if wc_unresolved:
        unresolved.append({"item": "working_capital_treatment", "status": "unresolved"})
    return {"net_financial_assets_usd_m": total, "items": rows, "working_capital_treatment": treatment,
            "working_capital_adjustment_usd_m": wc, "unresolved_items": unresolved}


def _assert_unique_ids(collections: list[list[dict]]) -> None:
    event_ids, right_owners = set(), {}
    for owner, collection in enumerate(collections):
        for item in collection:
            eid, rid = item.get("event_id") or item.get("cost_id"), item.get("economic_right_id")
            if eid and eid in event_ids:
                raise ValueError(f"Duplicate event/cost ID across SOTP components: {eid}")
            if rid and rid in right_owners and right_owners[rid] != owner:
                raise ValueError(f"Economic right is assigned to multiple SOTP components: {rid}")
            if eid:
                event_ids.add(eid)
            if rid:
                right_owners[rid] = owner


def compute(inputs: dict, assets: dict, contracts: dict) -> dict:
    as_of, fx, rate = inputs["valuation_date"], float(inputs["fx_usd_hkd"]), float(inputs["discount_rate"])
    scenarios = inputs["scenarios"]
    bridge = net_financial_assets_value(inputs["net_financial_assets"])
    if contracts is None or "events" not in contracts or "universe_complete" not in contracts:
        raise ValueError("Contract input requires events and universe_complete")
    required = ("clinical_assets", "discovery_programs", "platform_cash_flows",
                "corporate_cost_cash_flows", "future_collaboration_engine")
    missing = [key for key in required if key not in assets]
    if missing or "universe_complete" not in assets:
        raise ValueError(f"Asset input requires explicit sections and universe_complete: {missing}")
    share_data = inputs["shares"]
    treatment = share_data["convertible_treatment"]
    classifications = {x.get("classification") for x in inputs["net_financial_assets"].get("items", [])}
    debt_tags = {"convertible_debt", "convertible_liability"}
    if treatment == "none" and classifications & debt_tags:
        raise ValueError("Convertible liability exists but convertible_treatment is none")
    if treatment == "if_converted" and classifications & debt_tags:
        raise ValueError("If-converted shares are counted while convertible debt remains in the financial bridge")
    if treatment == "debt" and not classifications & debt_tags:
        raise ValueError("Convertible debt treatment requires the liability in the financial bridge")

    clinical_assets, discovery = assets["clinical_assets"], assets["discovery_programs"]
    ids = [x.get("asset_id") for x in clinical_assets] + [x.get("program_id") for x in discovery]
    if any(not x for x in ids) or len(ids) != len(set(ids)):
        raise ValueError("Clinical/discovery programs need unique IDs across both portfolios")
    event_sets = [contracts["events"], assets["platform_cash_flows"], assets["corporate_cost_cash_flows"]]
    for asset in clinical_assets:
        event_sets.extend([asset.get("commercial_cash_flows", []), asset.get("development_costs", [])])
        if asset.get("license_path"):
            event_sets.extend([asset["license_path"].get("cash_flows", []), asset["license_path"].get("costs", [])])
    for program in discovery:
        event_sets.extend([program.get("retained_economic_events", []), program.get("remaining_program_costs", [])])
    for cohort in assets["future_collaboration_engine"].get("cohorts", []):
        event_sets.extend([cohort.get("per_deal_events", []), cohort.get("cohort_costs", [])])
    _assert_unique_ids(event_sets)

    results = {}
    for scenario in scenarios:
        contract = value_event_schedule(contracts["events"], rate, as_of, scenario)
        clinical = [value_clinical_asset(x, rate, as_of, scenario) for x in clinical_assets]
        discovery_value = value_discovery_portfolio(discovery, rate, as_of, scenario)
        platform = value_event_schedule(assets["platform_cash_flows"], rate, as_of, scenario)
        corporate = value_event_schedule(assets["corporate_cost_cash_flows"], rate, as_of, scenario)
        future = value_future_collaboration_engine(assets["future_collaboration_engine"], rate, as_of,
                                                   scenario, set(ids))
        clinical_base = sum(x["selected_value_usd_m"] for x in clinical)
        clinical_low = sum(x["selected_value_low_usd_m"] for x in clinical)
        clinical_high = sum(x["selected_value_high_usd_m"] for x in clinical)
        equity = (bridge["net_financial_assets_usd_m"] + contract["pv_usd_m"] + clinical_base +
                  discovery_value["pv_usd_m"] + platform["pv_usd_m"] + corporate["pv_usd_m"] + future["pv_usd_m"])
        low = (bridge["net_financial_assets_usd_m"] + contract["pv_low_usd_m"] + clinical_low +
               discovery_value["pv_low_usd_m"] + platform["pv_low_usd_m"] + corporate["pv_low_usd_m"] + future["pv_low_usd_m"])
        high = (bridge["net_financial_assets_usd_m"] + contract["pv_high_usd_m"] + clinical_high +
                discovery_value["pv_high_usd_m"] + platform["pv_high_usd_m"] + corporate["pv_high_usd_m"] + future["pv_high_usd_m"])
        dilution = diluted_share_count(share_data, equity, fx)
        dilution_low, dilution_high = diluted_share_count(share_data, low, fx), diluted_share_count(share_data, high, fx)
        unresolved = (contract["unresolved_count"] + len(discovery_value["unresolved_program_ids"]) +
                     sum(1 for x in clinical if x["unresolved"]) + platform["unresolved_count"] +
                     corporate["unresolved_count"] + len(future["unresolved_cohorts"]) +
                     len(bridge["unresolved_items"]) + int(not contracts["universe_complete"]) + int(not assets["universe_complete"]))
        results[scenario] = {
            "net_financial_assets": bridge, "signed_contract_rights": contract,
            "clinical_assets": clinical, "discovery_portfolio": discovery_value,
            "independent_platform_cash_flows": platform, "corporate_cost_cash_flows": corporate,
            "future_collaboration_engine": future, "equity_value_usd_m": equity,
            "equity_value_known_range_low_usd_m": low, "equity_value_known_range_high_usd_m": high,
            "share_count": dilution, "share_count_low_case": dilution_low, "share_count_high_case": dilution_high,
            "value_per_share_hkd": equity / dilution["fully_diluted_shares_m"] * fx,
            "value_per_share_known_range_low_hkd": low / dilution_low["fully_diluted_shares_m"] * fx,
            "value_per_share_known_range_high_hkd": high / dilution_high["fully_diluted_shares_m"] * fx,
            "unresolved_count": unresolved, "valuation_complete": unresolved == 0,
        }
    return {"valuation_date": as_of, "fx_usd_hkd": fx, "discount_rate": rate,
            "model_version": "event_based_sotp_v2",
            "fully_diluted_share_method": "if_converted_plus_RSU_plus_treasury_stock_options",
            "net_financial_assets_before_scenarios": bridge, "scenarios": results}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", required=True, help="Run-specific inputs JSON")
    parser.add_argument("--assets", required=True, help="Run-specific asset portfolio JSON")
    parser.add_argument("--contracts", required=True, help="Run-specific contract events JSON")
    parser.add_argument("--out", required=True, help="Temporary output path")
    args = parser.parse_args()
    result = compute(load_json(Path(args.inputs)), load_json(Path(args.assets)), load_json(Path(args.contracts)))
    output = Path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Valuation date: {result['valuation_date']}")
    for name, row in result["scenarios"].items():
        print(f"{name:>5}: equity ${row['equity_value_usd_m']:.1f}m | "
              f"HK${row['value_per_share_hkd']:.2f}/share | unresolved {row['unresolved_count']}")
    print(f"Saved: {output}")


if __name__ == "__main__":
    main()
