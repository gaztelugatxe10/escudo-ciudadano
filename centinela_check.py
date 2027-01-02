from datetime import datetime
import json, os, shutil, sys

st = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
inf = open("INFORME_FALLO_IA.txt", encoding="utf-8").read() if os.path.exists("INFORME_FALLO_IA.txt") else ""
fallos, seg = st.get("fallos_fuentes", []), int(st.get("fallos_seguidos", 0))
fuentes = st.get("fuentes", {})
silencios = [k for k in ("Ayudas", "Miranda", "Educacion") if isinstance(fuentes.get(k), dict) and int(fuentes[k].get("items", 0)) == 0]
hay_cand = os.path.exists("contenido_candidato.json")
cand_ok = (os.path.getsize("contenido_candidato.json") > 10000) if hay_cand else (os.path.exists("contenido.json") and os.path.getsize("contenido.json") > 10000)
total_ok = int(st.get("total_items", 0)) >= 40
ok = (not fallos) and (not silencios) and total_ok and cand_ok and (seg < 2) and ("🚨" not in inf)

if hay_cand:
    import re as _re
    _d = json.load(open("contenido_candidato.json", encoding="utf-8"))
    _rx = _re.compile(r"avicultura|salmonela en avicultura|daños producidos por el lobo|especies cazables|coto de caza|seguros agrarios|vallados ganaderos|ha sido ganador|ganadores del concurso|pontevedra cf - cd mirand", _re.I)
    _lim = []
    for _x in _d.get("contenido", []):
        _tf = (_x.get("titulo", "") + " " + _x.get("descripcion", "") + " " + _x.pop("_texto_completo", "")).lower()
        if _rx.search(_tf): continue
        if "protagonista en los premios a la transformación empresarial" in _tf : _x["subcategoria"] = "info_local"; _x["subcategorias"] = ["info_local"]
        if _x.get("permanente") and any(str(y) in _tf for y in range(2020, datetime.now().year)) and not any(str(y) in _tf for y in (datetime.now().year, datetime.now().year + 1)): continue
        _lim.append(_x)
    _d["contenido"] = _lim
    _f = open("contenido_candidato.json", "w", encoding="utf-8"); _f.write(json.dumps(_d, ensure_ascii=False, indent=2)); _f.close()

if ok:
    if os.path.exists("contenido.bak1.json"): shutil.copy2("contenido.bak1.json", "contenido.bak2.json")
    if os.path.exists("contenido.json"): shutil.copy2("contenido.json", "contenido.bak1.json")
    if hay_cand: os.replace("contenido_candidato.json", "contenido.json")
    print(f"✅ JUEZ OK: Promovido contenido_candidato.json -> contenido.json ({st.get('total_items', 0)} tarjetas).")
    sys.exit(0)

print("🚨 JUEZ BLOQUEO — ALERTA DE SALUD MIRANDA AL DÍA (Conservada producción anterior intacta)")
if silencios: print(f"⚠️ Silencio falso (0 items): {', '.join(silencios)}")
print(inf.strip() or json.dumps(st, ensure_ascii=False, indent=2))
print("\n--- FICHA MAESTRA (MIRANDA='Mi Ciudad' | 6 botones 2x3 Ayudas y 6 Miranda) ---")
sys.exit(1)
