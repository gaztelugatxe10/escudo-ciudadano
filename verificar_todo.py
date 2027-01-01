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


all_js_html = idx + "\n" + "\n".join(open(f, encoding="utf-8").read() for f in JS_FILES)
fn_globales = set(re.findall(r'\bfunction\s+([a-zA-Z0-9_]+)\s*\(', all_js_html)) | set(re.findall(r'window\.([a-zA-Z0-9_]+)\s*=', all_js_html))
for oc in sorted(set(re.findall(r'on(?:click|input|change|submit)="([a-zA-Z0-9_]+)\(', all_js_html))):
    if oc not in fn_globales:
        errores.append(f"Boton HTML llama a funcion inexistente: {oc}()")

m_sw = re.search(r"miranda-al-dia-(v\d+)", open("sw.js", encoding="utf-8").read())
if m_sw and m_sw.group(1) not in idx:
    errores.append(f"Desajuste de version: sw.js tiene {m_sw.group(1)} pero index.html no")

for m_loc in re.finditer(r'\n\s{6,}(?:const|let)\s+(_[a-zA-Z0-9_]+)\s*=(?!\s*\{)', all_js_html):
    nom_loc = m_loc.group(1)
    if len(re.findall(r'\b' + nom_loc + r'\b', all_js_html)) > 1:
        # Comprobar si se usa fuera del bloque donde se declaro
        pos_ini = m_loc.start()
        fn_prev = list(re.finditer(r'\n\s{2,4}function\s+[a-zA-Z0-9_]+\s*\(', all_js_html[:pos_ini]))
        if fn_prev:
            otro_fn = re.search(r'\n\s{2,4}function\s+([a-zA-Z0-9_]+)\s*\(', all_js_html[pos_ini:])
            if otro_fn and re.search(r'\b' + nom_loc + r'\b', all_js_html[pos_ini + otro_fn.start():]):
                errores.append(f"Variable/funcion local {nom_loc} usada fuera de su funcion (riesgo ReferenceError)")

if errores:
    print("❌ ERRORES DETECTADOS:"); [print(" -", e) for e in errores]; sys.exit(1)
print("✅ VERIFICACION TOTAL OK: 6 JS + 6 scripts HTML + 4 Python + 0 duplicados + Zonas SHA-256 intactas.")
