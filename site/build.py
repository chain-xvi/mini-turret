from html import escape
import json
import base64
from budget import ROOT, CAP, check, money

site = ROOT / "site"
rows, total = check()
md = """# Mini Turret purchase basket

TinyTronics stock and prices as supplied for 2026-12-27. Includes 21% NL VAT, excludes shipping. Recheck before ordering. Prices cover full packs.

SKU | Item | Qty | Unit | Line
---|---|---:|---:|---:
"""
html = ""
for sku, item, qty, unit, cost, url in rows:
    md += f"{sku} | [{item}]({url}) | {qty} | {unit} | {cost}\n"
    html += f'<tr><td><a href="{escape(url)}">{escape(item)}</a><small>{sku}</small></td><td>{qty}</td><td>{unit}</td><td>{cost}</td></tr>'
md += f"""
**Total {money(total)}** · {money(CAP-total)} remaining.

Keep 000135, 000116 and 007623 unused and disconnected. Omitting these three purchases saves €1.90. Reuse a charger, wire, connectors, cardboard, tape and ties. Count any new purchases before ordering.
"""
page = (site / "template.html").read_text().replace("@ROWS@", html).replace("@TOTAL@", money(total)).replace("@LEFT@", money(CAP-total))
image = base64.b64encode((site / "turret.webp").read_bytes()).decode()
worker = f'const image = "{image}"\n' + "const page = " + json.dumps(page, ensure_ascii=False) + """
export default {
  async fetch(request) {
    const {pathname} = new URL(request.url)
    if (!['GET','HEAD'].includes(request.method)) return new Response(null,{status:405})
    if (pathname === '/turret.webp') {
      return new Response(request.method==='HEAD'?null:Uint8Array.from(atob(image),c=>c.charCodeAt(0)),
                          {headers:{'content-type':'image/webp','cache-control':'public,max-age=3600'}})
    }
    if (!['/','/index.html'].includes(pathname)) return new Response('Not found',{status:404})
    return new Response(request.method==='HEAD'?null:page,{headers:{
      'content-type':'text/html;charset=utf-8','x-content-type-options':'nosniff',
      'content-security-policy':"default-src 'none'; img-src 'self'; style-src 'unsafe-inline'; frame-ancestors 'none'"
    }})
  }
}
"""
(ROOT / "BOM.md").write_text(md)
(site / "index.html").write_text(page)
(site / "worker.mjs").write_text(worker)
