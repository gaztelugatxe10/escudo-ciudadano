import json, os, sys

st = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
inf = open("INFORME_FALLO_IA.txt", encoding="utf-8").read() if os.path.exists("INFORME_FALLO_IA.txt") else ""
fallos = st.get("fallos_fuentes", [])
seg = int(st.get("fallos_seguidos", 0))
fuentes = st.get("fuentes", {})
silencios = [k for k in ("Ayudas", "Miranda", "Educacion") if isinstance(fuentes.get(k), dict) and int(fuentes[k].get("items", 0)) == 0]
total_ok = int(st.get("total_items", 0)) >= 20
ok = (not fallos) and (not silencios) and total_ok and (seg < 2) and ("🚨" not in inf)

if ok:
    print(f"✅ Centinela OK: Todas las fuentes oficiales y enlaces sanos ({st.get('total_items', 0)} tarjetas).")
    sys.exit(0)

print("🚨 ALERTA DE SALUD — MIRANDA AL DÍA")
if silencios:
    print(f"⚠️ Fuentes críticas con 0 elementos (silencio falso): {', '.join(silencios)}")
print(inf.strip() or json.dumps(st, ensure_ascii=False, indent=2))
print("\n--- FICHA MAESTRA DEL PROYECTO (COPIAR Y PEGAR A LA IA) ---")
print("Proyecto: PWA 'Miranda al Día' (repo: gaztelugatxe10/escudo-ciudadano).")
print("Archivos: index.html, sw.js, actualizar_datos.py, centros_educacion.js, contenido.json, estado_robot.json.")
sys.exit(1)
