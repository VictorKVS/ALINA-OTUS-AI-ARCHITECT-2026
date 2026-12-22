"""Optional local UI regression; requires installed playwright and Chromium.
ALINA dashboard itself needs only a browser. No network or provider calls."""
import csv, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
HERE=Path(__file__).resolve().parent
def run():
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH","/usr/bin/chromium"),headless=True,args=["--no-sandbox"])
        page=browser.new_page(viewport={"width":1440,"height":900})
        errors=[]; requests=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("request",lambda r: requests.append(r.url) if r.url.startswith(("http://","https://")) else None)
        page.goto((HERE/"PRODUCT_DASHBOARD.html").as_uri())
        assert page.locator("#matrix tr").count()==13 and page.locator("#priceTable tr").count()==4
        print("PASS initial market and tariff rendering")
        page.select_option("#classFilter","Прямой конкурент")
        assert page.locator("#matrix tr").count()==3
        page.select_option("#classFilter","")
        page.fill("#search","Naumen")
        assert page.locator("#matrix tr").count()==1
        page.fill("#search","")
        print("PASS class and search filters")
        for cat,n in (("model",3),("implementation",3),("workspace",2),("seat",1)):
            page.select_option("#priceFilter",cat)
            assert page.locator("#priceTable tr").count()==n
        print("PASS tariff filters and separate currencies")
        econ=HERE.parent.parent/"12-economics/business_case/results/UNIT_ECONOMICS_36.csv"
        with econ.open(encoding="utf-8-sig",newline="") as f: rows=list(csv.DictReader(f,delimiter=";"))
        for r in rows:
            x=page.evaluate("""r=>{const c=D.costs.find(x=>x.case===r.cost_case&&x.stage===r.stage);const s=D.scenarios.find(x=>x.scenario===r.demand_scenario);return customer(c,s,1,s.acceptance_rate,s.realized_fraction,0)}""",r)
            for a,b in (("net","net_monthly_economic_value_rub"),("tco","tco_36m_rub"),("unitA","platform_full_cost_per_accepted_brief_36m_rub"),("unitQ","platform_opex_per_request_rub")):
                assert abs(x[a]-float(r[b]))<=.0051,(r,a,x[a])
        print("PASS 36/36 R18 scenario reconciliation (4 metrics each)")
        page.locator("#adoption").evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input'))}")
        assert "Нет" in page.locator("#metrics").inner_text() and "—" in page.locator("#metrics").inner_text()
        page.locator("#adoption").evaluate("(e)=>{e.value=100;e.dispatchEvent(new Event('input'))}")
        assert "293,04" in page.locator("#metrics").inner_text()
        print("PASS zero adoption and base M4")
        assert "49" in page.locator("#vendorDerived").inner_text()
        assert page.locator("#vendorMetrics strong").all_text_contents()[-1]=="3"
        page.select_option("#priceMode","quote")
        assert page.locator("#vendorMetrics strong").count()==0
        page.fill("#offeredPrice","50000")
        assert page.locator("#vendorMetrics strong").all_text_contents()[-1]=="3"
        page.fill("#offeredPrice","10400")
        assert page.locator("#vendorMetrics strong").all_text_contents()[-1]=="Нет"
        page.fill("#lost","4")
        assert "Ушедших" in page.locator("#vendorError").inner_text()
        print("PASS detailed vendor inputs, contract mode and invalid churn")
        page.set_viewport_size({"width":390,"height":844})
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth+1")
        print("PASS mobile overflow containment")
        assert not errors and not requests,(errors,requests)
        print("PASS no JS errors and no HTTP(S) requests")
        browser.close()
if __name__=="__main__": run()
