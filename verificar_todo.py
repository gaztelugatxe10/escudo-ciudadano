#!/usr/bin/env python3
import hashlib, json, os, py_compile, re, subprocess, sys

NODE = "/home/aita/herramientas/node/bin/node"
JS_FILES = ["seguridad_app.js", "motor_avisos.js", "servicios_fijos.js", "admin_panel.js", "centros_educacion.js", "sw.js"]
PY_FILES = ["actualizar_datos.py", "escudo_seguridad.py", "centinela_check.py", "verificar_todo.py"]
errores = []

for f in JS_FILES:
    r = subprocess.run([NODE, "--check", f], capture_output=True, text=True)
    if r.returncode != 0: errores.append(f"JS {f}: {r.stderr.strip()}")

idx = open("index.html", encoding="utf-8").read()
scripts = re.findall(r'<script(?![^>]*\bsrc=)[^>]*>([\s\S]*?)</script>', idx)
for k, sc in enumerate(scripts, 1):
    tmp = f"/tmp/_chk_{k}.js"
    open(tmp, "w", encoding="utf-8").write(sc)
    r = subprocess.run([NODE, "--check", tmp], capture_output=True, text=True)
    os.remove(tmp)
    if r.returncode != 0: errores.append(f"index.html script #{k}: {r.stderr.strip()}")

for p in PY_FILES:
    try: py_compile.compile(p, doraise=True)
    except Exception as e: errores.append(f"PY {p}: {e}")

defs = {}
for src, code in [("index.html", "\n".join(scripts))] + [(f, open(f, encoding="utf-8").read()) for f in JS_FILES]:
    for fn in re.findall(r'\bfunction\s+([a-zA-Z0-9_]+)\s*\(', code):
        defs.setdefault(fn, []).append(src)
dups = {k: v for k, v in defs.items() if len(v) > 1}
if dups: errores.append(f"Funciones duplicadas: {dups}")

zonas = json.load(open("zonas_protegidas.json", encoding="utf-8"))
for nom, cfg in zonas.items():
    t = open(cfg.get("archivo", "index.html"), encoding="utf-8").read()
    i = t.find(cfg["ini"]); j = t.find(cfg["fin"], i)
    h = hashlib.sha256(t[i:j].encode("utf-8")).hexdigest() if (i != -1 and j > i) else ""
    if h != cfg["hash"]: errores.append(f"Zona protegida alterada: {nom}")


for src, code in [("index.html", "\n".join(scripts))] + [(f, open(f, encoding="utf-8").read()) for f in JS_FILES]:
    sin_str = re.sub(r"(['\"`])(?:\\.|(?!\1).)*\1", "", code)
    if "??" in sin_str or "?." in sin_str:
        errores.append(f"Operador moderno (?? o ?.) incompatible con Android 7 en {src}")

if errores:
    print("❌ ERRORES DETECTADOS:"); [print(" -", e) for e in errores]; sys.exit(1)
print("✅ VERIFICACION TOTAL OK: 6 JS + 6 scripts HTML + 4 Python + 0 duplicados + Zonas SHA-256 intactas.")
