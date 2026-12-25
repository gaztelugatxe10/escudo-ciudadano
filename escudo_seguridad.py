import json, os, re, sys

CAND = "contenido_candidato.json"
if not os.path.exists(CAND):
    print("🚨 ESCUDO: No existe contenido_candidato.json")
    sys.exit(1)

d = json.load(open(CAND, encoding="utf-8"))
items = d.get("contenido", [])
if not isinstance(items, list) or len(items) < 15:
    print(f"🚨 ESCUDO: Lote inválido o insuficiente ({len(items) if isinstance(items, list) else 0})")
    sys.exit(1)

pat_xss = re.compile(r"(<script|<iframe|javascript:|data:text/html|onerror=|onload=)", re.I)
pat_pi = re.compile(r"(ignore previous instructions|ignora las instrucciones anteriores|system prompt)", re.I)

for it in items:
    txt = f"{it.get('titulo','')} {it.get('descripcion','')}"
    enl = str(it.get('enlace', '')).strip()
    if pat_xss.search(txt) or pat_pi.search(txt):
        print(f"🚨 ESCUDO BLOQUEO (XSS/PromptInjection): {it.get('titulo','')[:60]}")
        sys.exit(1)
    if enl and not enl.startswith("https://"):
        print(f"🚨 ESCUDO BLOQUEO (Enlace no HTTPS): {enl[:70]}")
        sys.exit(1)

if os.path.exists("index.html"):
    idx = open("index.html", encoding="utf-8").read()
    for tel in ("tel:016", "tel:112", "tel:061"):
        if tel not in idx:
            print(f"🚨 ESCUDO BLOQUEO: Falta teléfono crítico {tel} en index.html")
            sys.exit(1)

print(f"✅ ESCUDO OK: {len(items)} tarjetas auditadas limpias y teléfonos críticos verificados.")
