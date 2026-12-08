import unittest

from src.model import (
    _event_pv, compute, diluted_share_count, patient_funnel_peak_sales,
    value_clinical_asset, value_discovery_portfolio, value_event_schedule,
    value_future_collaboration_engine,
)


class EventValuationTests(unittest.TestCase):
    def test_missing_event_fields_are_unresolved_not_zero(self):
        r=value_event_schedule([{"event_id":"x","contract_state":"conditional"}],0.1,"2026-12-08")
        self.assertEqual(r["pv_usd_m"],0); self.assertEqual(r["unresolved_count"],1); self.assertFalse(r["complete"])

    def test_accounting_recognition_does_not_remove_unpaid_right(self):
        e={"event_id":"earned-unpaid","contract_state":"earned","accounting_state":"recognized","cash_state":"unpaid",
           "net_cash_flow_usd_m":100,"event_probability":1,"collection_probability":0.95,"event_year":2027}
        r=_event_pv(e,"base",0.1,"2026-01-01")
        self.assertTrue(r["included"]); self.assertAlmostEqual(r["pv_usd_m"],95/1.1)

    def test_received_cash_is_not_valued_again(self):
        e={"event_id":"received","contract_state":"earned","cash_state":"received","net_cash_flow_usd_m":100,
           "event_probability":1,"event_year":2027}
        self.assertFalse(_event_pv(e,"base",0.1,"2026-01-01")["included"])

    def test_signed_cost_cash_flow_remains_negative(self):
        r=value_event_schedule([{"event_id":"cost","net_cash_flow_usd_m":-20,"event_probability":1,"event_year":2027}],0.1,"2026-01-01")
        self.assertLess(r["pv_usd_m"],0)

    def test_unknown_base_amount_preserves_range(self):
        r=value_event_schedule([{"event_id":"range","net_cash_flow_low_usd_m":10,"net_cash_flow_high_usd_m":30,
                                 "event_probability":0.5,"event_year":2027}],0,"2026-01-01")
        self.assertFalse(r["complete"]); self.assertEqual(r["pv_usd_m"],0)
        self.assertEqual(r["pv_low_usd_m"],5); self.assertEqual(r["pv_high_usd_m"],15)

    def test_patient_funnel_uses_disjoint_segments(self):
        r=patient_funnel_peak_sales([{"segment_id":"US","population":1000,"diagnosed_share":0.5,"eligible_share":0.4,
            "peak_penetration":0.25,"net_annual_price_usd":1000,"retained_commercial_share":0.8}])
        self.assertAlmostEqual(r["peak_net_sales_usd_m"],0.04)

    def test_patient_funnel_requires_retained_commercial_share(self):
        with self.assertRaises(ValueError):
            patient_funnel_peak_sales([{"segment_id":"US","population":1000,"diagnosed_share":0.5,
                "eligible_share":0.4,"peak_penetration":0.25,"net_annual_price_usd":1000}])

    def test_earned_receivable_requires_collection_probability(self):
        r=value_event_schedule([{"event_id":"rec","contract_state":"earned","cash_state":"unpaid",
            "net_cash_flow_usd_m":25,"event_year":2027}],0.1,"2026-01-01")
        self.assertEqual(r["unresolved_count"],1); self.assertFalse(r["complete"])

    def test_multiple_events_can_share_one_economic_right(self):
        r=value_event_schedule([
            {"event_id":"royalty-2028","economic_right_id":"royalty-right","net_cash_flow_usd_m":10,"event_probability":1,"event_year":2028},
            {"event_id":"royalty-2029","economic_right_id":"royalty-right","net_cash_flow_usd_m":12,"event_probability":1,"event_year":2029}
        ],0,"2026-01-01")
        self.assertEqual(r["pv_usd_m"],22)


class ClinicalAssetTests(unittest.TestCase):
    def test_stage_gated_costs_are_probability_weighted(self):
        a={"asset_id":"a","remaining_success_probability":0.5,
           "commercial_cash_flows":[{"event_id":"sales","net_cash_flow_usd_m":100,"event_probability":1,"event_year":2028}],
           "development_costs":[{"cost_id":"phase3","net_cost_usd_m":40,"incurrence_probability":0.5,"event_year":2027}]}
        r=value_clinical_asset(a,0,"2026-01-01")
        self.assertAlmostEqual(r["self_development"]["value_usd_m"],30)

    def test_license_values_all_retained_future_events(self):
        a={"asset_id":"a","remaining_success_probability":0.5,
           "commercial_cash_flows":[{"event_id":"sales","net_cash_flow_usd_m":100,"event_probability":1,"event_year":2028}],
           "development_costs":[],"realization_paths_mutually_exclusive":True,
           "license_path":{"cash_flows":[{"event_id":"upfront","net_cash_flow_usd_m":10,"event_probability":1,"event_year":2027},
              {"event_id":"milestone","net_cash_flow_usd_m":80,"event_probability":0.5,"event_year":2029}],"costs":[]}}
        r=value_clinical_asset(a,0,"2026-01-01")
        self.assertEqual(r["license_path"]["value_usd_m"],50); self.assertEqual(r["selected_value_usd_m"],50)

    def test_nonexclusive_paths_require_resolution(self):
        a={"asset_id":"a","remaining_success_probability":0.5,"commercial_cash_flows":[],"development_costs":[],
           "license_path":{"cash_flows":[],"costs":[]}}
        with self.assertRaises(ValueError): value_clinical_asset(a,0.1,"2026-01-01")

    def test_cost_schedule_uses_scenario_specific_incurrence_and_amount(self):
        a={"asset_id":"a","remaining_success_probability":1,
           "commercial_cash_flows":[{"event_id":"sales","net_cash_flow_usd_m":100,"event_probability":1,"event_year":2027}],
           "development_costs":[{"cost_id":"phase3","net_cost_usd_m":10,"incurrence_probability":1,"event_year":2027,
             "scenarios":{"bear":{"net_cost_usd_m":30,"incurrence_probability":1},"base":{"net_cost_usd_m":10,"incurrence_probability":1}}}]}
        bear=value_clinical_asset(a,0,"2026-01-01","bear")
        base=value_clinical_asset(a,0,"2026-01-01","base")
        self.assertEqual(bear["selected_value_usd_m"],70)
        self.assertEqual(base["selected_value_usd_m"],90)


class PortfolioAndDilutionTests(unittest.TestCase):
    def test_discovery_programs_are_individually_valued(self):
        p=[{"program_id":"p1","retained_economic_events":[{"event_id":"p1-license","net_cash_flow_usd_m":20,
           "event_probability":0.5,"event_year":2027}],"remaining_program_costs":[]}]
        r=value_discovery_portfolio(p,0,"2026-01-01")
        self.assertEqual(r["pv_usd_m"],10); self.assertEqual(r["program_count"],1)

    def test_future_engine_rejects_current_asset_overlap(self):
        e={"cohorts":[{"cohort_id":"c","program_ids":["p1"],"new_program_count":1,
           "deal_conversion_probability":0.5,"per_deal_events":[],"cohort_costs":[]}]}
        with self.assertRaises(ValueError): value_future_collaboration_engine(e,0.1,"2026-01-01",existing_program_ids={"p1"})

    def test_future_engine_does_not_assume_missing_per_deal_probability(self):
        e={"cohorts":[{"cohort_id":"c","new_program_count":2,"deal_conversion_probability":0.5,
           "per_deal_events":[{"event_id":"milestone","net_cash_flow_usd_m":100,"event_year":2028}],
           "cohort_costs":[]}]}
        r=value_future_collaboration_engine(e,0.1,"2026-01-01")
        self.assertFalse(r["complete"])
        self.assertEqual(r["unresolved_cohorts"][0]["reason"],"incomplete_event_or_cost_schedule")

    def test_option_dilution_uses_treasury_stock_method(self):
        r=diluted_share_count({"issued_m":100,"convertible_treatment":"none","convertible_shares_if_converted_m":0,"rsu_shares_m":0,"options":[{"shares_m":10,"strike_hkd":5}]},1000,7.8)
        self.assertGreater(r["fully_diluted_shares_m"],100); self.assertLess(r["option_incremental_shares_m"],10)

    def test_compute_uses_explicit_sections_and_completeness(self):
        i={"valuation_date":"2026-12-08","fx_usd_hkd":7.8,"discount_rate":0.1,"shares":{"issued_m":100,"convertible_treatment":"none","convertible_shares_if_converted_m":0,"rsu_shares_m":0,"options":[]},
           "net_financial_assets":{"items":[{"name":"cash","direction":"asset","amount_usd_m":100}],
                                   "working_capital_treatment":"no_separate_adjustment"},"scenarios":{"base":{}}}
        a={"universe_complete":True,"clinical_assets":[],"discovery_programs":[],"platform_cash_flows":[],
           "corporate_cost_cash_flows":[],"future_collaboration_engine":{"cohorts":[]}}
        r=compute(i,a,{"universe_complete":True,"events":[]})
        self.assertEqual(r["scenarios"]["base"]["equity_value_usd_m"],100)
        self.assertEqual(r["scenarios"]["base"]["value_per_share_hkd"],7.8)
        self.assertTrue(r["scenarios"]["base"]["valuation_complete"])


if __name__ == "__main__":
    unittest.main()
