import json, os, shutil, sys

st = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
inf = open("INFORME_FALLO_IA.txt", encoding="utf-8").read() if os.path.exists("INFORME_FALLO_IA.txt") else ""
fallos, seg = st.get("fallos_fuentes", []), int(st.get("fallos_seguidos", 0))
fuentes = st.get("fuentes", {})
silencios = [k for k in ("Ayudas", "Miranda", "Educacion") if isinstance(fuentes.get(k), dict) and int(fuentes[k].get("items", 0)) == 0]
hay_cand = os.path.exists("contenido_candidato.json")
cand_ok = (os.path.getsize("contenido_candidato.json") > 10000) if hay_cand else (os.path.exists("contenido.json") and os.path.getsize("contenido.json") > 10000)
total_ok = int(st.get("total_items", 0)) >= 20
ok = (not fallos) and (not silencios) and total_ok and cand_ok and (seg < 2) and ("🚨" not in inf)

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
