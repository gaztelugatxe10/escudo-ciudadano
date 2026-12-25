import html, json, os, re, sys

CAND = "contenido_candidato.json"
if not os.path.exists(CAND):
    print("🚨 ESCUDO: No existe contenido_candidato.json"); sys.exit(1)

d = json.load(open(CAND, encoding="utf-8"))
items = d.get("contenido", [])
if not isinstance(items, list) or len(items) < 15:
    print("🚨 ESCUDO: Lote inválido o insuficiente"); sys.exit(1)

pat_xss = re.compile(r"(<script|<iframe|<svg[^>]+on\w+=|javascript:|data:text/html|on(error|load|click)=)", re.I)
pat_pi = re.compile(r"(ignore previous instructions|ignora las instrucciones anteriores|system prompt)", re.I)

for it in items:
    raw = f"{it.get('titulo','')} {it.get('descripcion','')}"
    txt = html.unescape(html.unescape(raw))
    enl = str(it.get('enlace', '')).strip()
    if pat_xss.search(txt) or pat_pi.search(txt):
        print(f"🚨 ESCUDO BLOQUEO (XSS/PromptInjection): {it.get('titulo','')[:60]}"); sys.exit(1)
    if enl and (not enl.startswith("https://") or "@" in enl.split("/")[2]):
        print(f"🚨 ESCUDO BLOQUEO (URL sospechosa): {enl[:70]}"); sys.exit(1)

if os.path.exists("aviso_urgente.json"):
    av = json.load(open("aviso_urgente.json", encoding="utf-8"))
    if not isinstance(av, dict) or pat_xss.search(html.unescape(str(av))):
        print("🚨 ESCUDO BLOQUEO: aviso_urgente.json corrupto o inseguro"); sys.exit(1)

if os.path.exists("index.html"):
    idx = open("index.html", encoding="utf-8").read()
    for tel in ("tel:016", "tel:112", "tel:061"):
        if tel not in idx: print(f"🚨 ESCUDO BLOQUEO: Falta {tel}"); sys.exit(1)

print(f"✅ ESCUDO x10.000 OK: {len(items)} tarjetas auditadas limpias y teléfonos críticos intactos.")
