/** Offline JS/DOM-contract regression. No browser/rendering verification. */
import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";
import {fileURLToPath} from "node:url";
import path from "node:path";
const here=path.dirname(fileURLToPath(import.meta.url));
const html=fs.readFileSync(path.join(here,"PRODUCT_DASHBOARD.html"),"utf8");
const payload=html.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1];
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,1);
class Element {
 constructor(tag="div"){this.tag=tag;this.children=[];this.value="";this.textContent="";this.style={};this.handlers={}}
 append(...args){this.children.push(...args)}
 replaceChildren(...args){this.children=args}
 addEventListener(event,fn){this.handlers[event]=fn}
 checkValidity(){return true}
}
const ids={};for(const m of html.matchAll(/ id="([^"]+)"/g))ids[m[1]]=new Element();
ids.data.textContent=payload;
Object.assign(ids.stage,{value:"M4"});ids.costCase.value="BASE";ids.demand.value="ENTERPRISE_ILLUSTRATIVE";ids.adoption.value="100";ids.acceptance.value="80";ids.realization.value="75";ids.rework.value="0";ids.priceFilter.value="subscription";
const document={getElementById:id=>ids[id],createElement:tag=>new Element(tag)};
const context=vm.createContext({document,Intl,Math,Number,console});
vm.runInContext(scripts[0][1],context);
const ev=s=>vm.runInContext(s,context);
const input=(id,value,event="input")=>{ids[id].value=String(value);ids[id].handlers[event]()};
assert.equal(ids.matrix.children.length,13);assert.equal(ids.priceTable.children.length,4);console.log("PASS initial rendering contract");
input("classFilter","Прямой конкурент");assert.equal(ids.matrix.children.length,3);input("classFilter","");input("search","Naumen");assert.equal(ids.matrix.children.length,1);input("search","");console.log("PASS class/search filters");
for(const [cat,n] of [["model",3],["implementation",3],["workspace",2],["seat",1]]){input("priceFilter",cat,"change");assert.equal(ids.priceTable.children.length,n)}console.log("PASS tariff filters");
const csv=fs.readFileSync(path.join(here,"../../12-economics/business_case/results/UNIT_ECONOMICS_36.csv"),"utf8").replace(/^\uFEFF/,"").trim().split(/\r?\n/);const heads=csv.shift().split(";");const rows=csv.map(line=>Object.fromEntries(line.split(";").map((v,i)=>[heads[i],v])));
for(const r of rows){const x=ev("(()=>{const r="+JSON.stringify(r)+";const c=D.costs.find(x=>x.case===r.cost_case&&x.stage===r.stage);const s=D.scenarios.find(x=>x.scenario===r.demand_scenario);return customer(c,s,1,s.acceptance_rate,s.realized_fraction,0)})()");for(const [a,b] of [["net","net_monthly_economic_value_rub"],["tco","tco_36m_rub"],["unitA","platform_full_cost_per_accepted_brief_36m_rub"],["unitQ","platform_opex_per_request_rub"]])assert.ok(Math.abs(x[a]-Number(r[b]))<=.0051,JSON.stringify([r.stage,r.cost_case,a,x[a],r[b]]))}
assert.equal(rows.length,36);console.log("PASS 36/36 R18 scenario reconciliation (4 metrics each)");
input("adoption",0);assert.equal(ev("customer(D.costs.find(c=>c.stage==='M4'&&c.case==='BASE'),D.scenarios[2],0,.8,.75,0).unitA"),null);input("adoption",100);assert.ok(ids.metrics.children.some(c=>c.children[1].textContent==="293,04 ₽"));console.log("PASS zero adoption and base M4");
const base=ev("deriveVendor(Object.fromEntries(D.vendorInputs.fields.map(x=>[x.id,x.value])),'cost')");
for(const [k,v] of Object.entries({qualified:10,newClients:2,n:4,v:10400,f:115600,unitFull:39300,calculated:49125,p:49125,revenue:196500,net:39300,be:3})) assert.equal(base[k],v,k);
assert.equal(ids.vendorDerived.children.length,8);console.log("PASS 18-variable supplier decomposition and sourced R12 illustration");
input("priceMode","quote","change");assert.equal(ids.vendorMetrics.children.length,0);
input("offeredPrice",50000);assert.equal(ids.vendorMetrics.children.at(-1).children[1].textContent,"3");
input("offeredPrice",10400);assert.equal(ids.vendorMetrics.children.at(-1).children[1].textContent,"Нет");console.log("PASS entered contract price and zero contribution");
input("lost",4);assert.match(ids.vendorError.textContent,/Ушедших/);input("lost",1);
input("priceMode","cost","change");input("referenceN",0);assert.equal(ids.vendorMetrics.children.length,0);input("referenceN",4);input("targetMargin",100);assert.equal(ids.vendorMetrics.children.length,0);input("targetMargin",20);console.log("PASS invalid volume/margin/lost-client gates");
input("existing",0);input("lost",0);input("leads",0);assert.equal(ids.vendorDerived.children[2].children[1].textContent,"0,0");assert.equal(ev("deriveVendor({...Object.fromEntries(D.vendorInputs.fields.map(x=>[x.id,x.value])),existing:0,leads:0,lost:0},'cost').net"),-115600);console.log("PASS zero-customer fixed cost retained");
assert.ok(!/<script[^>]+src=|<link[^>]+rel=["']stylesheet|\bfetch\s*\(|XMLHttpRequest/.test(html));assert.equal(ev("D.market.competitors.every(x=>x.source&&x.action)"),true);console.log("PASS offline static dependency and source contract");
console.log("BROWSER VISUAL/UI E2E: NOT_RUN (Chromium executable unavailable); mock DOM only.");
