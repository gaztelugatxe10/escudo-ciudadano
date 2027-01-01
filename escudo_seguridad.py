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

limpios, filtrados = [], 0
for it in items:
    raw = f"{it.get('titulo','')} {it.get('descripcion','')}"
    txt = html.unescape(html.unescape(raw))
    enl = str(it.get('enlace', '')).strip()
    if pat_xss.search(txt) or pat_pi.search(txt):
        filtrados += 1; continue
    if enl and (not enl.startswith("https://") or "@" in enl.split("/")[2]):
        filtrados += 1; continue
    limpios.append(it)

if len(limpios) < 15:
    print(f"🚨 ESCUDO BLOQUEO: Demasiadas tarjetas inválidas ({len(limpios)} válidas)"); sys.exit(1)

d["contenido"] = limpios
json.dump(d, open(CAND, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

if os.path.exists("aviso_urgente.json"):
    av = json.load(open("aviso_urgente.json", encoding="utf-8"))
    if not isinstance(av, dict) or pat_xss.search(html.unescape(str(av))):
        print("🚨 ESCUDO BLOQUEO: aviso_urgente.json corrupto o inseguro"); sys.exit(1)

txt_ui = "".join(open(f, encoding="utf-8").read() for f in ("index.html", "servicios_fijos.js") if os.path.exists(f))
if txt_ui:
    for tel in ("'016'", "'112'", "'061'"):
        if tel not in txt_ui: print(f"🚨 ESCUDO BLOQUEO: Falta {tel}"); sys.exit(1)

print(f"✅ ESCUDO x10.000 OK: {len(limpios)} tarjetas limpias ({filtrados} descartadas en cuarentena).")
