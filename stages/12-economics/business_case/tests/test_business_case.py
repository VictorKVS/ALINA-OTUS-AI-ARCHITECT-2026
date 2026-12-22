"""R18.3 arithmetic tests; no business or financial outcome qualification."""
import sys
import unittest
from decimal import Decimal as D
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from business_case import calculate, load_inputs

class CaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        costs, scenarios=load_inputs()
        cls.cost=next(c for c in costs if c["case"]=="BASE" and c["stage"]=="M4")
        cls.demand=next(s for s in scenarios if s["scenario"]=="ENTERPRISE_ILLUSTRATIVE")

    def test_base_r12(self):
        r=calculate(self.cost,self.demand)
        self.assertEqual(r["requests_month"],D(40000))
        self.assertEqual(r["accepted_briefs_month"],D(6400))
        self.assertEqual(r["saved_hours_month"],D(5120))
        self.assertEqual(r["realized_equivalent_hours_month"],D(3840))
        self.assertEqual(r["gross_productivity_value_rub_month"],D(8448000))
        self.assertEqual(r["net_monthly_economic_value_rub"],D(7381339))
        self.assertEqual(r["tco_36m_rub"],D(67517336))
        self.assertEqual(r["net_36m_economic_value_rub"],D(236610664))
    def test_units_distinct(self):
        r=calculate(self.cost,self.demand)
        self.assertEqual(r["platform_opex_per_request_rub"],D(1066661)/40000)
        self.assertEqual(r["platform_opex_per_accepted_brief_rub"],D(1066661)/6400)
        self.assertEqual(r["platform_full_cost_per_accepted_brief_36m_rub"],D(67517336)/(36*6400))
    def test_break_even(self):
        r=calculate(self.cost,self.demand)
        self.assertEqual(r["break_even_accepted_briefs_month"],D(809))
        self.assertEqual(r["break_even_attempts_month"],D(1011))
        self.assertLess((r["break_even_accepted_briefs_month"]-1)*r["realized_value_per_accepted_rub"],r["opex_rub_month"])
    def test_payback(self):
        r=calculate(self.cost,self.demand)
        self.assertEqual(r["payback_months_after_target"],D(29117540)/D(7381339))
    def test_no_demand(self):
        r=calculate(self.cost,self.demand,adoption=0)
        self.assertIsNone(r["platform_opex_per_request_rub"])
        self.assertIsNone(r["platform_full_cost_per_accepted_brief_36m_rub"])
        self.assertIsNone(r["payback_months_after_target"])
    def test_no_acceptance(self):
        r=calculate(self.cost,self.demand,acceptance=0)
        self.assertIsNone(r["platform_opex_per_accepted_brief_rub"])
        self.assertIsNone(r["break_even_accepted_briefs_month"])
        self.assertEqual(r["net_monthly_economic_value_rub"],-D(1066661))
    def test_no_realization(self):
        r=calculate(self.cost,self.demand,realization=0)
        self.assertIsNone(r["payback_months_after_target"])
        self.assertIsNone(r["break_even_attempts_month"])
    def test_failed_extra_work(self):
        r=calculate(self.cost,self.demand,adoption=".5",acceptance=".7",realization=".5",failed_extra_hours=".1")
        self.assertEqual(r["additional_failed_labor_rub_month"],D(264000))
        self.assertEqual(r["net_monthly_economic_value_rub"],D(1133339))
        self.assertGreater(r["expanded_cost_per_accepted_brief_36m_rub"],r["platform_full_cost_per_accepted_brief_36m_rub"])
    def test_negative_stress(self):
        r=calculate(self.cost,self.demand,adoption=".25",acceptance=".6",realization=".35",failed_extra_hours=".25")
        self.assertEqual(r["net_monthly_economic_value_rub"],-D(767461))
        self.assertIsNone(r["payback_months_after_target"])
    def test_invalid_inputs(self):
        for kwargs in ({"adoption":2},{"acceptance":-1},{"realization":1.1},{"failed_extra_hours":-1}):
            with self.assertRaises(ValueError): calculate(self.cost,self.demand,**kwargs)
        with self.assertRaises(ValueError): calculate(self.cost,{**self.demand,"requests_per_task":0})
    def test_zero_investment(self):
        r=calculate({**self.cost,"cumulative_investment_from_M1_rub":0},self.demand)
        self.assertIsNone(r["roi_36m_on_investment_pct"])

if __name__=="__main__": unittest.main()
