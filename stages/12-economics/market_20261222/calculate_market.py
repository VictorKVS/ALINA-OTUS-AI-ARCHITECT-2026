"""R18.3 market anchor sensitivity. Formula sources: ../FORMULA_REGISTER_R18.md.
No network or additional dependencies. Illustrative pricing, not measured capacity."""
import json, csv, unittest
from decimal import Decimal as D
from pathlib import Path
HERE=Path(__file__).resolve().parent
def d(x): return D(str(x))
def power_cost(kw,h,factor,tariff): return d(kw)*d(h)*d(factor)*d(tariff)
def pv(initial, monthly, annual, months=36):
    r=(1+d(annual))**(D(1)/12)-1
    return d(initial)+sum(d(monthly)/(1+r)**t for t in range(1,months+1))
def write(name,rows):
    with (HERE/'results'/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';',lineterminator='\n')
        w.writeheader(); w.writerows({k: format(v,'.2f') if isinstance(v,D) else v for k,v in row.items()} for row in rows)
def main():
    x=json.loads((HERE/'PRICE_INPUTS.json').read_text(encoding='utf-8'))
    a=x['assumptions']; n=a['horizon_months']; (HERE/'results').mkdir(exist_ok=True)
    cloud=[]
    for p in x['cloud_vm']:
        for h in a['billable_hours']:
            c=d(p['price_hour'])*h
            cloud.append(dict(id=p['id'],source=p['source'],hours=h,rub_hour=d(p['price_hour']),monthly_rub=c,tco36_vm_only_rub=c*n,pv36_at_15pct_rub=pv(0,c,.15,n)))
    write('GPU_RENT.csv',cloud)
    local=[]
    for h in a['billable_hours']:
        for e in a['electricity_rub_kwh']:
            for kind,initial,kw,f,support in [
                ('EXISTING_3060',0,a['existing_pc_kw'],a['existing_pc_facility_factor'],0),
                ('NEW_5090',x['workstation']['price_rub'],a['new_workstation_kw'],a['new_workstation_facility_factor'],a['new_workstation_support_month'])]:
                energy=power_cost(kw,h,f,e); m=energy+support
                local.append(dict(id=kind,hours=h,tariff_assumed=e,capex_rub=initial,monthly_energy_rub=energy,monthly_direct_rub=m,tco36_direct_rub=initial+n*m,pv36_at_15pct_rub=pv(initial,m,.15,n)))
    write('LOCAL_COMPUTE.csv',local)
    labor=[]
    for p in x['salary_spb']:
        for f in a['salary_to_loaded_proxy_factors']:
            labor.append(dict(role=p['role'],source=p['source'],salary_median_month=p['salary_month'],assumed_multiplier=f,productive_hours=a['productive_hours_month'],loaded_proxy_rub_hour=d(p['salary_month'])*d(f)/a['productive_hours_month']))
    write('LABOR_PROXY.csv',labor)
    # Reprice customer time only, leaving R12 investment and OPEX intact.
    # No claim of re-priced entire architecture or salary equivalence.
    root=HERE.parent/'model'
    model=json.loads((root/'ASSUMPTIONS.json').read_text(encoding='utf-8-sig'))
    with (root/'results/MATURITY_COSTS.csv').open(encoding='utf-8-sig',newline='') as f:
        costs=list(csv.DictReader(f,delimiter=';'))
    result=[]
    scenarios={s['scenario']:s for s in model['benefit_scenarios']}
    for c in costs:
        if c['case']!='BASE': continue
        for s in scenarios.values():
            q=d(s['requests_per_day'])*d(s['workdays'])
            accepted=q/d(s['requests_per_task'])*d(s['acceptance_rate'])
            o=d(c['endpoint_opex_rub_month']); initial=d(c['cumulative_investment_from_M1_rub'])
            for f in a['salary_to_loaded_proxy_factors']:
                rate=d(180000)*d(f)/a['productive_hours_month']
                gross=accepted*d(s['saved_hours_per_accepted_task'])*d(s['realized_fraction'])*rate
                net=gross-o
                result.append(dict(stage=c['stage'],demand=s['scenario'],assumed_salary_factor=f,analyst_rate_proxy=rate,monthly_value=gross,monthly_net_economic_value=net,platform_cost_per_accepted=(initial+36*o)/(36*accepted),simple_payback_months=initial/net if net>0 else 'NONE',illustrative_npv_36m_at_15pct=-pv(initial,-net,.15,n)))
    write('BUSINESS_RATE_SENSITIVITY.csv',result)
    assert len(cloud)==32 and len(local)==24 and len(labor)==18 and len(result)==36
    print('MARKET SCENARIOS: 32 cloud / 24 local / 18 labor / 36 business; arithmetic only')
class Tests(unittest.TestCase):
    def test_cloud(self): self.assertEqual(d(69.52)*160,D('11123.20'))
    def test_energy(self): self.assertEqual(power_cost(.35,160,1.1,12),D('739.200'))
    def test_zero_discount(self): self.assertEqual(pv(100,20,0,36),820)
    def test_discount(self): self.assertLess(pv(100,20,.15,36),820)
    def test_cash_sign(self): self.assertEqual(-pv(100,-20,0,36),620)
if __name__=='__main__': main()
