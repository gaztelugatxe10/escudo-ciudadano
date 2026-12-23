import json, os, sys

st = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
inf = open("INFORME_FALLO_IA.txt", encoding="utf-8").read() if os.path.exists("INFORME_FALLO_IA.txt") else ""
fallos = st.get("fallos_fuentes", [])
seg = int(st.get("fallos_seguidos", 0))
ok = (not fallos) and (seg < 2) and ("🚨" not in inf)

if ok:
    print("✅ Centinela OK: Todas las fuentes oficiales y enlaces sanos.")
    sys.exit(0)

print("🚨 ALERTA DE SALUD — MIRANDA AL DÍA")
print(inf.strip() or json.dumps(st, ensure_ascii=False, indent=2))
print("\n--- FICHA MAESTRA DEL PROYECTO (COPIAR Y PEGAR A LA IA) ---")
print("Proyecto: PWA 'Miranda al Día' (repo: gaztelugatxe10/escudo-ciudadano).")
print("Archivos: index.html, sw.js, actualizar_datos.py, contenido.json, estado_robot.json.")
print("Reglas: 100% español, honestidad técnica radical, permiso previo antes de dar código, candados .git/hooks.")
sys.exit(1)
