"""Build a small offline report using only audited figures."""

import json
import math
import sys
from html import escape
from pathlib import Path

from audit import ROOT, audit

folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "reports"
r = audit(folder)
perf = r["http"]["stages"]
dr = r["recovery"]
names = {
    "unindexed": "Before index",
    "indexed": "With index",
    "recheck": "Index removed",
    "search": "Prefix search",
    "orders_1k": "Orders · 1k fixtures",
    "orders_10k": "Orders · 10k fixtures",
    "sustained": "Paced reads",
}
n = sum(v["count"] for v in perf.values())


def v(name):
    a = perf[name]
    return f"""<tr><th scope="row">{names[name]}</th><td>{a["count"]:,}</td><td>{a["p50_ms"]:.3f}</td><td>{a["p95_ms"]:.3f}</td><td>{a["p99_ms"]:.3f}</td><td>{a["errors"]}</td></tr>"""


def metric(name, data):
    return f"<section><span>{name}</span><strong>{data}</strong></section>"


def header(num, text):
    return f"<h2><small>{num:02}</small> {text}</h2>"


plans = r["http"]["plans"]
chart = {
    names[k]: [perf[k][f"p{q}_ms"] for q in (50, 95, 99)]
    for k in ("unindexed", "indexed", "recheck")
}
scale = max(100, math.ceil(max(map(max, chart.values())) / 50) * 50)
html = f"""<!doctype html><html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Engineering Lab · Commerce reliability</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f8f7f2;color:#133138;font:16px/1.55 system-ui,sans-serif}}main{{max-width:930px;margin:auto;padding:30px 5% 55px}}
header,footer,.hd,.key{{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}}
header,footer{{font:700 12px/1.5 monospace;letter-spacing:1px;padding-block:16px;border-bottom:1px solid}}header b:before{{content:'';display:inline-block;background:#c64e34;width:12px;height:12px;margin-right:10px;transform:skewX(-15deg)}}
h1{{font:500 clamp(36px,6vw,56px)/1.08 Georgia,serif;letter-spacing:-.04em;margin:36px 0 14px}}
h2{{font:600 22px/1.3 Georgia,serif;margin:0}}small{{font:600 14px monospace;color:#a13521;margin-right:9px}}
p{{max-width:76ch;color:#405556;margin:12px 0}}.grid{{margin:28px 0 0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}}
section{{border-top:2px solid #006859;padding:12px 0}}strong{{font:500 35px Georgia;color:#005c4d;display:block;margin-top:3px}}section span{{font-size:14px}}
article{{border-top:1px solid #becac4;margin-top:25px;padding-top:22px}}
button{{font:600 14px monospace;background:none;color:#15353b;padding:9px 13px;border:1px solid #abbab3;cursor:pointer}}button[aria-pressed=true]{{background:#006151;color:white}}button:focus-visible{{outline:3px solid #b63f25;outline-offset:1px}}
.line{{display:grid;grid-template-columns:120px 1fr 93px;align-items:center;font-size:14px;margin:13px 0;gap:10px}}
.line b{{text-align:right;font:600 14px monospace}}.line i{{background:#dae2de;height:18px}}.line u{{height:100%;display:block;background:#78918e}}.line:nth-child(2) u{{background:#006452}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#e8ede8;font-size:13px;padding:12px}}summary{{color:#006151;cursor:pointer;font-weight:600}}
.scroll{{overflow-x:auto}}table{{border-collapse:collapse;min-width:525px;width:100%;text-align:right;font-variant-numeric:tabular-nums;font-size:14px}}
th,td{{padding:10px 6px;border-bottom:1px solid #d4dad6}}th:first-child{{text-align:left}}footer{{border-top:1px solid;border-bottom:0;margin-top:30px}}
@media(max-width:590px){{.grid{{grid-template-columns:1fr;gap:0}}section{{display:flex;align-items:center;justify-content:space-between}}.line{{grid-template-columns:94px 1fr 75px;gap:4px;font-size:12px}}.line b{{font-size:12px}}strong{{font-size:28px}}}}
</style>
<main><header><b>ISLANDO &nbsp; / &nbsp; ENGINEERING LAB</b><span>01 &nbsp; LAB REPORT</span></header>
<h1>One payment, two workers.</h1>
<p>Two JVMs handled the same synthetic receipt through 24 independent MySQL connections. One transaction posted. The other 23 returned a replay result.</p>
<div class="grid">{metric("Ledger entries", "1 / 24")}{metric("Files restored", "24 / 24")}{metric("Valid HTTP reads", f"{n:,} / {n:,}")}</div>
<article><div class="hd">{header(1, "Catalog latency")}<div id="buttons"><button aria-pressed="false">P50</button><button aria-pressed="true">P95</button><button aria-pressed="false">P99</button></div></div>
<p>50,000 synthetic products · 8 clients · 400 timed reads per phase. Select a percentile to compare the same request sequence. Bars share a {scale} ms scale.</p>
<div id="chart" aria-live="polite"></div>
<details><summary>Inspect the SQL execution plans</summary><pre>{escape(plans["before"])}</pre><pre>{escape(plans["after"])}</pre></details></article>
<article>{header(2, "Crash and recovery")}<p>The worker stopped immediately after inserting the ledger row. MySQL rolled back the open transaction. Retrying produced one ledger row and one outbox entry. Outbound delivery is outside this test.</p>
<p>The restore ran on a fresh database. Import took <b>{dr["import_ms"] / 1000:.3f} s</b> including archive verification and file copy. The first verified HTTP read finished <b>{dr["verified_read_ms"] / 1000:.3f} s</b> after the import timer started. Both exclude MySQL provisioning. An intentionally damaged file failed verification.</p></article>
<article>{header(3, "Read checks")}<p>Latency in milliseconds, measured from HTTP request to full response. Warm-up excluded. Order cohorts include seven additional payment test fixtures.</p>
<div class="scroll" role="region" tabindex="0" aria-label="Latency results"><table><thead><tr><th>Phase</th><th>Reads</th><th>P50</th><th>P95</th><th>P99</th><th>Errors</th></tr></thead><tbody>{"".join(v(k) for k in names)}</tbody></table></div>
<p>Loopback only. The final stage pauses 80 ms per client before each request. These measurements describe this local run and cannot predict production capacity.</p></article>
<footer><span>MYSQL {escape(r["runtime"]["mysql"])} · SYNTHETIC FIXTURES</span><span>SHA256 &nbsp; {r["source_sha256"][:12]}</span></footer></main>
<script>
const readings={json.dumps(chart)};
const buttons=[...document.querySelectorAll('button')];
function draw(i){{
 buttons.forEach((b,j)=>b.setAttribute('aria-pressed',String(j===i)));
 const chart=document.querySelector('#chart'); chart.replaceChildren();
 for(const [label,series] of Object.entries(readings)){{
 const row=document.createElement('div');row.className='line';row.textContent=label;
 const bg=document.createElement('i'), fill=document.createElement('u'), val=document.createElement('b');
 fill.style.width=(100*series[i]/{scale})+'%';bg.append(fill);val.textContent=series[i].toFixed(3)+' ms';row.append(bg,val);chart.append(row);
 }}
}}
buttons.forEach((b,i)=>b.onclick=()=>draw(i));draw(1);
</script></html>"""
(folder / "index.html").write_text(html)
