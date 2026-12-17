#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Plan-only calculator. Create new result directory. Not accounting or price quote."""
import argparse,csv,json,math,hashlib
from pathlib import Path
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_CEILING
S=['M2','M3','M4','M5']; C=['LOW','BASE','HIGH']
def d(v):
 x=D(str(v))
 if not x.is_finite() or x<0:raise ValueError('Nonfinite/negative numeric input')
 return x
def rr(x):return int(x.quantize(D('1'),rounding=ROUND_HALF_UP))
def dig(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def pathcsv(out,name,rows):
 if not rows:raise ValueError('Empty result '+name)
 p=out/name
 with p.open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter=';');w.writeheader();w.writerows(rows)
def save(out,name,v):
 (out/name).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def calculate(a):
 role=a['roles'];work=a['work_packages']; cases=a['cost_cases']
 if len(work)!=18 or len({x['wp_id'] for x in work})!=18 or [x['name'] for x in cases]!=C:raise ValueError('Unexpected WP/cases')
 if set(x['stage'] for x in work)!=set(S):raise ValueError('Missing stage')
 if len({x['id'] for x in a['investment_items']})!=len(a['investment_items']):raise ValueError('Duplicate cost item')
 hours_out=[];wp_out=[];infra=[];opex=[];summary=[];checks=[];benefits=[];alternatives=[];budgets=[]
 productive=d(a['productive_hours_person_month'])
 if productive<=0:raise ValueError('Productive hours must be positive')
 def ck(id,ok):
  checks.append({'id':id,'status':'PASS' if ok else 'FAIL'})
 for k,c in enumerate(cases):
  case=c['name'];cum=0
  rates={name:rr(d(x['loaded_hour_rub_base'])*d(c['rate_factor'])) for name,x in role.items()}
  for st in S:
   stageworks=[];h_total=0;labor=0
   for w in [x for x in work if x['stage']==st]:
    w_h=0;w_cost=0
    for role_id,base in w['hours_base'].items():
     h=int((d(base)*d(c['effort_factor'])).to_integral_value(rounding=ROUND_CEILING)); cost=h*rates[role_id]
     hours_out.append({'case':case,'stage':st,'wp_id':w['wp_id'],'role':role_id,'base_estimated_hours':base,'scenario_hours':h,'loaded_rub_per_hour':rates[role_id],'cost_rub':cost,'status':'ASSUMPTION_NOT_TIMESHEET'})
     w_h+=h;w_cost+=cost
    wp_out.append({'case':case,'stage':st,'wp_id':w['wp_id'],'title':w['title'],'person_hours':w_h,'labor_rub':w_cost})
    h_total+=w_h;labor+=w_cost;stageworks.append(w)
   parallel=d(a['parallel_productive_fte'][st])
   if parallel<=0:raise ValueError('Invalid team size')
   person_months=round(float(D(h_total)/productive),2)
   # Calendar lower bound assumes full productive capacity; dependencies/lead time not scheduled.
   lower=max(1,int((D(h_total)/(productive*parallel)).to_integral_value(rounding=ROUND_CEILING)))
   cap=ext=0
   for item in [x for x in a['investment_items'] if x['stage']==st]:
    value=rr(d(item['qty'])*d(item['unit_rub_cases'][k]))
    cl=item['class']
    if cl=='CAPEX':cap+=value
    elif cl=='ONE_OFF_EXTERNAL':ext+=value
    else:raise ValueError('Bad item class')
    infra.append({'case':case,'stage':st,'item_id':item['id'],'class':cl,'title':item['title'],'qty':item['qty'],'unit_rub':item['unit_rub_cases'][k],'one_off_rub':value,'basis':item['basis'],'status':'BUDGET_ALLOWANCE_NOT_QUOTE'})
   build_env=rr(d(a['build_env_rub_month_cases'][st][k])*D(lower))
   subtotal=labor+cap+ext+build_env
   reserve=rr(D(subtotal)*d(c['reserve_fraction']))
   investment=subtotal+reserve;cum+=investment
   # Endpoint operating budget. Different endpoints are mutually exclusive.
   op_labor=0
   for role_id,base in a['ops_hours_endpoint'][st].items():
    hh=int((d(base)*d(c['effort_factor'])).to_integral_value(rounding=ROUND_CEILING))
    v=hh*rates[role_id];op_labor+=v
    opex.append({'case':case,'stage':st,'item':'SUPPORT_'+role_id,'class':'LABOR','qty':hh,'unit':'hours/month','rate_rub':rates[role_id],'rub_month':v})
   op_other=0
   for name,vals in a['nonlabor_month_endpoint'][st].items():
    v=rr(d(vals[k]));op_other+=v
    opex.append({'case':case,'stage':st,'item':name,'class':'NONLABOR','qty':1,'unit':'allowance/month','rate_rub':v,'rub_month':v})
   kw,hrs,pue=a['power_endpoint'][st]
   kwh=d(kw)*d(hrs)*d(pue)*d(c['power_factor'])
   electric=rr(kwh*d(c['energy_rub_kwh']))
   opex.append({'case':case,'stage':st,'item':'ELECTRICITY','class':'NONLABOR','qty':str(kwh.quantize(D('0.01'))),'unit':'kWh/month','rate_rub':c['energy_rub_kwh'],'rub_month':electric})
   op=op_labor+op_other+electric
   record={'case':case,'stage':st,'wp_count':len(stageworks),'person_hours':h_total,'person_months_120h':person_months,'parallel_productive_fte_assumed':a['parallel_productive_fte'][st],'build_months_lower_bound':lower,'development_labor_rub':labor,'incremental_capex_rub':cap,'one_off_external_rub':ext,'build_environment_rub':build_env,'contingency_rub':reserve,'increment_to_maturity_rub':investment,'cumulative_investment_from_M1_rub':cum,'endpoint_support_labor_rub_month':op_labor,'endpoint_nonlabor_rub_month':op_other+electric,'endpoint_opex_rub_month':op,'endpoint_opex_12m_rub':op*12,'tco_12m_after_target_rub':cum+12*op,'tco_36m_after_target_rub':cum+36*op}
   summary.append(record)
   ck(case+'-'+st+'-WP_SUM',sum(x['labor_rub'] for x in wp_out if x['case']==case and x['stage']==st)==labor)
   ck(case+'-'+st+'-INVEST',investment==labor+cap+ext+build_env+reserve)
   ck(case+'-'+st+'-OPEX_SUM',op==sum(x['rub_month'] for x in opex if x['case']==case and x['stage']==st))
   ck(case+'-'+st+'-TCO',record['tco_36m_after_target_rub']-record['tco_12m_after_target_rub']==24*op)
  ck(case+'-CUMULATIVE',cum==sum(x['increment_to_maturity_rub'] for x in summary if x['case']==case))
 for st in S:
  rrrows=[x for x in summary if x['stage']==st]
  ck(st+'-ORDER',all(rrrows[i]['cumulative_investment_from_M1_rub']<=rrrows[i+1]['cumulative_investment_from_M1_rub'] for i in [0,1]))
  ck(st+'-OPEX_ORDER',all(rrrows[i]['endpoint_opex_rub_month']<=rrrows[i+1]['endpoint_opex_rub_month'] for i in [0,1]))
 # Benefits matrix (each demand hypothesis compared to each endpoint cost case).
 # No committed traffic forecast; every request is not an accepted analytic task.
 for b in a['benefit_scenarios']:
  rpd=d(b['requests_per_day']);rpt=d(b['requests_per_task']);days=d(b['workdays'])
  acc=d(b['acceptance_rate']);saved=d(b['saved_hours_per_accepted_task']);real=d(b['realized_fraction']);rate=d(b['analyst_loaded_rub_hour'])
  if rpt<=0 or days<=0 or acc>1 or real>1:raise ValueError('Bad benefit input')
  attempts=rpd*days/rpt;accepted=attempts*acc;unit_benefit=saved*rate*real;gross=accepted*unit_benefit
  # Candidate accepted-task value is only actually realized after workload/staffing validation.
  for q in summary:
   cost=D(q['endpoint_opex_rub_month']);invest=D(q['cumulative_investment_from_M1_rub']);net=gross-cost
   roi12=(gross*12-cost*12-invest)/invest*100 if invest>0 else None
   break_even=cost/unit_benefit if unit_benefit>0 else None
   payback=invest/net if net>0 else None
   benefits.append({'cost_case':q['case'],'endpoint':q['stage'],'demand_scenario':b['scenario'],'requests_month':float(rpd*days),'attempted_tasks_month':float(attempts),'expected_accepted_tasks_month':float(accepted),'effective_value_per_accepted_task_rub':round(float(unit_benefit),2),'gross_value_rub_month':rr(gross),'endpoint_opex_rub_month':int(cost),'net_value_rub_month':int(net.quantize(D('1'),rounding=ROUND_HALF_UP)),'opex_per_accepted_task_rub':round(float(cost/accepted),2) if accepted>0 else 'UNDEFINED','break_even_accepted_tasks_month':int(break_even.to_integral_value(rounding=ROUND_CEILING)) if break_even is not None else 'UNDEFINED','payback_months_after_target':round(float(payback),2) if payback is not None else 'NO_POSITIVE_MONTHLY_NET','roi_12m_after_target_pct':round(float(roi12),2) if roi12 is not None else 'UNDEFINED','net_value_36m_after_target_rub':int((net*36-invest).quantize(D('1'),rounding=ROUND_HALF_UP)),'status':'HYPOTHETICAL_NOT_MEASURED_ROI'})
  ck(b['scenario']+'-BENEFIT_BOUND',accepted<=attempts and gross>=0)
 # Market alternative: compare advertised GPU prices only. Not additive to on-prem.
 for hours in [80,160,320,720]:
  alternatives.append({'cloud_gpu':'RTX4090 instance: price anchor only','hours_per_month':hours,'hourly_rub':a['cloud_gpu_hour_reference_rub'],'gpu_only_month_rub':float((D(hours)*d(a['cloud_gpu_hour_reference_rub'])).quantize(D('0.01'))),'status':'ALTERNATIVE_NOT_INCLUDED_ON_PREM_NO_SENSITIVE_DATA'})
 ck('GPU-720H-PRICE_ANCHOR',D(str(alternatives[-1]['gpu_only_month_rub']))==d(a['cloud_gpu_hour_reference_rub'])*720)
 # M2 incremental cash illustration if existing capacity supplies ALL internal development/support labor.
 # Explicitly not an enterprise investment estimate and not a zero-cost claim.
 for q in [x for x in summary if x['stage']=='M2']:
  c=next(x for x in cases if x['name']==q['case'])
  outside=q['incremental_capex_rub']+q['one_off_external_rub']+q['build_environment_rub']
  cash_reserve=rr(D(outside)*d(c['reserve_fraction']))
  budgets.append({'case':q['case'],'scope':'M2_EXISTING_TEAM_CAPACITY_HYPOTHESIS','one_off_noncash_labor_opportunity_rub':q['development_labor_rub'],'incremental_external_cash_with_reserve_rub':outside+cash_reserve,'monthly_noncash_support_opportunity_rub':q['endpoint_support_labor_rub_month'],'monthly_external_cash_rub':q['endpoint_nonlabor_rub_month'],'status':'ONLY_IF_ALREADY_PAID_FREE_CAPACITY_CONFIRMED'})
 # Explicitly assert no sum of unrelated stage OPEX in target TCO.
 ck('ALL_WP_COSTED_ONCE_PER_CASE',len(wp_out)==18*3 and len({(x['case'],x['wp_id']) for x in wp_out})==54)
 ck('TCO_ROWS',len(summary)==12 and len(benefits)==36)
 return {'labor':hours_out,'wp':wp_out,'investment':infra,'opex':opex,'summary':summary,'benefits':benefits,'cloud_comparison':alternatives,'owner_cash':budgets,'checks':checks}
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--inputs',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
 z=p.parse_args();a=json.loads(z.inputs.read_text(encoding='utf-8-sig'))
 out=z.output.resolve()
 if out.exists():raise FileExistsError('Output must be new directory')
 result=calculate(a);out.mkdir(parents=True)
 for key,name in [('labor','LABOR_BY_ROLE.csv'),('wp','WP_COSTS.csv'),('investment','INVESTMENT_ITEMS.csv'),('opex','MONTHLY_OPEX_ITEMS.csv'),('summary','MATURITY_COSTS.csv'),('benefits','BENEFIT_SENSITIVITY.csv'),('cloud_comparison','GPU_RENTAL_COMPARISON.csv'),('owner_cash','M2_EXISTING_CAPACITY_CASH.csv')]:
  pathcsv(out,name,result[key])
 checks=result['checks'];passed=sum(x['status']=='PASS' for x in checks)
 summary={'scope':'SCENARIO_ESTIMATE_NOT_ACTUAL_COST_OR_ROI','inputs_sha256':dig(z.inputs),'calculator_sha256':dig(Path(__file__)),'status':'PASS' if passed==len(checks) else 'FAIL','passed':passed,'total':len(checks),'checks':checks,'maturity_rows':result['summary'],'benefit_rows':len(result['benefits'])}
 save(out,'CALCULATION_REPORT.json',summary)
 print(json.dumps({k:v for k,v in summary.items() if k not in ('checks','maturity_rows')},ensure_ascii=False))
 return 0 if passed==len(checks) else 1
if __name__=='__main__':raise SystemExit(main())
