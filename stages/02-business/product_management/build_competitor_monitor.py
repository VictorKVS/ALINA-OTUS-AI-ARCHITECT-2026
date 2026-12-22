"""Generate a local evidence monitor from reviewed public signals; no network."""
from html import escape as e
import json
from pathlib import Path
from urllib.parse import urlparse
P = Path(__file__).resolve().parent
def read():
    d=json.loads((P/"COMPETITIVE_SIGNALS.json").read_text(encoding="utf-8"))
    rows=d["signals"]
    assert len({r["id"] for r in rows})==len(rows)
    assert all(r["grade"] in d["grades"] and all(r[k] for k in ("fact","inference","limit","next_step","date","checked")) and urlparse(r["source"]).scheme=="https" for r in rows)
    assert {r["company"] for r in rows}<={w["company"] for w in d["watchlist"]}
    return d
def build():
    d=read(); rows=d["signals"]
    def opts(items): return "".join(f'<option>{e(s)}</option>' for s in sorted(set(items)))
    def row(r):
        return f'<tr data-kind="{e(r["kind"])}" data-grade="{e(r["grade"])}" data-company="{e(r["company"])}"><td><b>{e(r["company"])}</b><br>{e(r["id"])} · {e(r["date"])}<br><span class="grade">{e(r["grade"])} · {e(r["kind"])}</span></td><td><strong>{e(str(r["value"]))} {e(r["unit"])}</strong><br>{e(r["fact"])}</td><td>{e(r["inference"])}</td><td>{e(r["limit"])}</td><td><a href="{e(r["source"],quote=True)}" rel="noopener noreferrer">Источник</a><p>{e(r["next_step"])}</p><small>Проверено: {e(r["checked"])}</small></td></tr>'
    def watch(w):
        link=e(w["source"],quote=True)
        return f'<tr><td>{e(w["company"])}</td><td>{e(w["status"])}</td><td><a href="{link}">Источник / документация</a></td><td>{e(w["next"])}</td></tr>'
    style=(P/"dashboard.template.html").read_text(encoding="utf-8").split("<style>",1)[1].split("</style>",1)[0]
    html=f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ALINA | Мониторинг конкурентов</title><style>{style}
    .scroll{{overflow:auto}}table{{width:100%;border-collapse:collapse;min-width:950px}}th,td{{padding:13px;border-bottom:1px solid #d5dfe6;text-align:left;vertical-align:top}}th{{background:#edf2f7}}.grade{{color:#087c78;font-weight:600}}.fig{{font-size:clamp(22px,3vw,34px);font-weight:700;color:#087c78}}.mini{{background:#f1f5f7;border-radius:10px;padding:15px}}[hidden]{{display:none!important}}</style></head>
    <body><header><h1>ALINA · Конкурентная разведка</h1><p>Проверяемые коммерческие и технические сигналы · {e(d['as_of'])}</p><nav><a href="PRODUCT_DASHBOARD.html">Продукт и экономика</a><a href="#signals">Реестр сигналов</a><a href="#watch">Контур наблюдения</a><a href="COMPETITIVE_INTELLIGENCE.md">Методика</a></nav></header><main>
    <section><h2>Срез рынка</h2><div class="grid2"><div class="mini"><div class="fig">{len(rows)}</div>Сигналов с источниками</div><div class="mini"><div class="fig">{len(set(r['company'] for r in rows))} / {len(d['watchlist'])-1}</div>Альтернатив с количественными или техническими сигналами</div><div class="mini"><div class="fig">6,60 млн ₽</div>Naumen KMS&amp;LMS · НМЦ лицензий</div><div class="mini"><div class="fig">15,19 млн ₽</div>Naumen KMS&amp;LMS · НМЦ внедрения</div></div><p class="warning">Ручной исследовательский срез, а не работающий фоновый сборщик. НМЦ не является оплатой; данные разных компаний и налоговых режимов не объединяются в прогноз. Сигнал C не используется как подтвержденная ставка.</p></section>
    <section id="signals"><h2>Сигналы и гипотезы</h2><p>{' · '.join(e(k+': '+v) for k,v in d['grades'].items())}</p><div class="controls"><label>Компания<select id="company"><option value="">Все</option>{opts(r['company'] for r in rows)}</select></label><label>Тип<select id="kind"><option value="">Все</option>{opts(r['kind'] for r in rows)}</select></label><label>Доказательность<select id="grade"><option value="">Все</option>{opts(r['grade'] for r in rows)}</select></label></div><p id="count" aria-live="polite">{len(rows)} сигналов</p><div class="scroll"><table><thead><tr><th>Дата и объект</th><th>Факт</th><th>Гипотеза / применение</th><th>Ограничение</th><th>Источник и следующий шаг</th></tr></thead><tbody id="rows">{''.join(row(r) for r in rows)}</tbody></table></div></section>
    <section id="watch"><h2>Контур мониторинга</h2><p>Ежедневно — закупки; еженедельно — релизы, прайс и вакансии; ежемесячно — кейсы; ежеквартально — отчетность. <a href="COMPETITIVE_INTELLIGENCE.md">Регламент и источники</a>.</p><div class="scroll"><table><thead><tr><th>Альтернатива</th><th>Статус разведки</th><th>Источник</th><th>Следующая проверка</th></tr></thead><tbody>{''.join(watch(w) for w in d['watchlist'])}</tbody></table></div></section></main>
    <script>const filters=['company','kind','grade'];function update(){{let n=0;for(const row of document.querySelectorAll('#rows tr')){{row.hidden=!filters.every(k=>!document.getElementById(k).value||row.dataset[k]===document.getElementById(k).value);if(!row.hidden)n++;}}document.getElementById('count').textContent=n+' сигналов';}}for(const k of filters)document.getElementById(k).addEventListener('change',update);</script></body></html>"""
    (P/"COMPETITOR_MONITOR.html").write_text(html,encoding="utf-8",newline="\n")
    print(f"CI: {len(rows)} signals; {len(d['watchlist'])} watchlist entries")
if __name__=="__main__": build()
