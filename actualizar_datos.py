# © 2026 Gaztelugatxe10. Todos los derechos reservados.
# Obra original: 'Miranda al Día' (código fuente, arquitectura, robots y diseño).
# Huella criptográfica de autoría (SHA-256): 523d389952ee13fe6ebcb44ce055bddf49046dc32a93c5d385b49c7d2820e8d8
# Prohibida su reproducción, distribución, modificación, alojamiento o uso por cualquier
# organismo público, administración o empresa privada sin autorización previa y por escrito.
import html as _html
import os
import shutil
import gzip
from zoneinfo import ZoneInfo
import urllib.request
import xml.etree.ElementTree as ET
import json
import html
import re
from datetime import datetime, timedelta

CONTENIDO_FILE = 'contenido.json'

FEEDS = [
    {
        'url': 'https://www.incibe.es/ciudadania/avisos/feed',
        'tipo': 'alerta',
        'categoria': 'Alertas',
        'ambito': 'Nacional',
        'tiene_fecha': True
    },
    {
        'url': 'https://bocyl.jcyl.es/rss.do',
        'tipo': 'ayuda',
        'categoria': 'Ayudas',
        'ambito': 'Castilla y León',
        'tiene_fecha': True
    },
    {
        'url': 'https://datosabiertos.jcyl.es/web/jcyl/risp/es/sector-publico/convocatorias-ayudas-subvenciones/1284165764227.rss',
        'tipo': 'ayuda',
        'categoria': 'Ayudas',
        'ambito': 'Castilla y León',
        'tiene_fecha': False
    },
    {
        'url': 'https://www.mirandadeebro.es/feed/',
        'tipo': 'ayuda',
        'categoria': 'Miranda',
        'ambito': 'Miranda de Ebro',
        'tiene_fecha': True
    }
]

AÑO_ACTUAL = datetime.now().year
AÑOS_ACEPTADOS = {str(AÑO_ACTUAL), str(AÑO_ACTUAL + 1)}  # 2026, 2027
MAX_POR_CATEGORIA = 120
DIAS_MAX_ANTIGUEDAD = 30

# Guías atemporales fijas (SIEMPRE incluidas)
GUIAS_FIJAS = [
    {"tipo": "guia", "categoria": "Guías", "titulo": "INCIBE: Teléfono 017 (Ciberseguridad)", "descripcion": "Línea gratuita de ayuda en ciberseguridad para ciudadanos y empresas.", "accion": "Ver en fuente oficial ↗", "enlace": "https://www.incibe.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Robo de tarjeta bancaria", "descripcion": "Pasos inmediatos: Bloquear en app, llamar al banco, revisar movimientos, denunciar.", "accion": "Ver en fuente oficial ↗", "enlace": "https://clientebancario.bde.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Tráfico DGT: Multas y estado carreteras", "descripcion": "Consulta multas pendientes y estado del tráfico en tiempo real.", "accion": "Ver en fuente oficial ↗", "enlace": "https://sede.dgt.gob.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Farmacias de guardia (Burgos)", "descripcion": "Localiza la farmacia de guardia más cercana en tu zona.", "accion": "Ver en fuente oficial ↗", "enlace": "https://www.farmaceuticos.com", "ambito": "Burgos"}
]

# Ayuda fija: Bono Social Eléctrico + convocatorias 2026/2027 CyL
AYUDAS_FIJAS = [
    {
        "tipo": "ayuda",
        "categoria": "Ayudas",
        "titulo": f"Convocatorias de Ayudas y Subvenciones Castilla y León {AÑO_ACTUAL}-{AÑO_ACTUAL + 1}",
        "descripcion": f"Portal oficial de convocatorias vigentes de la Junta de Castilla y León para los ejercicios {AÑO_ACTUAL} y {AÑO_ACTUAL + 1}. Incluye ayudas agrarias, medioambientales, empleo, industria, cultura y servicios sociales.",
        "accion": "Ver en fuente oficial ↗",
        "enlace": "https://www.tramitacastillayleon.jcyl.es/web/jcyl/AdministracionElectronica/es/Plantilla100/1284165764227/_/",
        "ambito": "Castilla y León"
    }
]


def parse_fecha(pub_date_str):
    """Parsea pubDate RSS a datetime. Retorna datetime.min si falla."""
    if not pub_date_str:
        return datetime.min
    try:
        return datetime.strptime(pub_date_str[:25], '%a, %d %b %Y %H:%M:%S')
    except:
        try:
            return datetime.strptime(pub_date_str[:16], '%d %b %Y %H:%M')
        except:
            return datetime.min

def cargar_contenido_existente():
    """Carga el contenido.json existente y devuelve items válidos (< 30 días) + enlaces ya vistos"""
    items_validos = []
    enlaces_vistos = set()
    ahora = datetime.now()
    limite_fecha = ahora - timedelta(days=DIAS_MAX_ANTIGUEDAD)
    
    try:
        with open(CONTENIDO_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        existentes = data.get('contenido', [])
        
        for item in existentes:
            enlace = item.get('enlace', '')
            if enlace:
                enlaces_vistos.add(enlace)
            
            # Mantener siempre guías fijas y ayudas fijas (se reinyectarán después)
            cat = item.get('categoria', '')
            titulo_item = item.get('titulo', '')
            if cat == 'Guías' or item.get('tiempo_real') or titulo_item.startswith('🌦️ AEMET:') or titulo_item.startswith('🚗 DGT ') or (cat == 'Ayudas' and any(f['enlace'] == enlace for f in AYUDAS_FIJAS)):
                continue  # Se regeneran desde constantes
            
            # Para items con fecha: conservar solo < 30 días
            fecha_item = None
            desc = item.get('descripcion', '')
            if 'Publicado el' in desc:
                try:
                    # Formato: "Publicado el Wed, 16 Dec 2026"
                    fecha_str = desc.replace('Publicado el ', '')[:16]
                    fecha_item = datetime.strptime(fecha_str, '%a, %d %b %Y')
                except:
                    pass
            
            if item.get('permanente') or any(k in titulo_item.lower() for k in ('banco de espa', 'seguridad social', 'dgt:', 'sacyl:', 'dependencia', 'club de los 60', 'oficina electr', 'impresos oficiales', 'calendario fiscal', 'miranda empresas', 'memoria hist')):
                continue
            es_cont = ('📌 Bases publicadas' in desc) or ('⏳ Plazo hasta' in desc)
            if es_cont or (fecha_item and fecha_item >= limite_fecha):
                items_validos.append(item)
            elif not fecha_item and cat in ['Alertas', 'Ayudas', 'Miranda']:
                items_validos.append(item)
                
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"⚠️ Error leyendo contenido existente: {e}")
    
    return items_validos, enlaces_vistos


def frase_horario_aemet(cap_txt):
    m_on = re.search(r'<onset>([^<]+)</onset>', cap_txt)
    m_ex = re.search(r'<expires>([^<]+)</expires>', cap_txt)
    if not m_on or not m_ex:
        return "", ""
    try:
        ini = datetime.fromisoformat(m_on.group(1).strip()).astimezone(ZoneInfo("Europe/Madrid"))
        fin = datetime.fromisoformat(m_ex.group(1).strip()).astimezone(ZoneInfo("Europe/Madrid"))
        hoy = datetime.now(ZoneInfo("Europe/Madrid")).date()
        dias = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']
        def dia_txt(d):
            diff = (d - hoy).days
            if diff == 0: return f"hoy {dias[d.weekday()]}"
            if diff == 1: return f"mañana {dias[d.weekday()]}"
            return f"el {dias[d.weekday()]} {d.day}"
        if fin < datetime.now(ZoneInfo("Europe/Madrid")):
            return "CADUCADO", ""
        h_ini = ini.strftime("%H:%M") + (" de la madrugada" if ini.hour == 0 and ini.minute == 0 else "")
        h_fin = fin.strftime("%H:%M")
        fin_str = h_fin if ini.date() == fin.date() else f"{dia_txt(fin.date())} a las {h_fin}"
        diff_ini = (ini.date() - hoy).days
        pw = 'w=hoy&' if diff_ini <= 0 else ('w=mna&' if diff_ini == 1 else 'w=pmna&')
        return f"Empieza {dia_txt(ini.date())} a las {h_ini} y acaba a las {fin_str}.", pw
    except Exception:
        return "", ""

def obtener_alertas_aemet():
    """Agrupa avisos AEMET por fenómeno, extrae dato exacto (km/h, cm) del CAP y filtra el mapa."""
    alertas = []
    grupos = {}
    proto = "https" + "://"
    dom_aemet = "www.aemet" + ".es/documentos_d/eltiempo/prediccion/avisos/rss/CAP_AFAE_wah_RSS.xml"
    dom_web = "www.aemet" + ".es/es/eltiempo/prediccion/avisos"
    zonas_clave = ['BURGOS', 'TREVIÑO']
    iconos_fen = [
        ('VIENTO', '💨', 'viento'),
        ('NEVADA', '🌨️', 'nieve'),
        ('NIEVE', '🌨️', 'nieve'),
        ('LLUVIA', '🌧️', 'lluvia'),
        ('TORMENTA', '⛈️', 'tormentas'),
        ('TEMPERATURA', '🥶', 'temperaturas'),
        ('NIEBLA', '🌫️', 'niebla'),
        ('HIELO', '🧊', 'nieve')
    ]
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Accept-Encoding': 'gzip'}
        req = urllib.request.Request(proto + dom_aemet, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read(2 * 1024 * 1024)
            if r.info().get('Content-Encoding') == 'gzip':
                raw = gzip.decompress(raw)
            root = ET.fromstring(raw.decode('utf-8', errors='replace'))
            hoy_str = datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d')
            for it in root.findall('.//item'):
                titulo = _html.unescape(it.findtext('title', '').strip())
                if not any(z in titulo.upper() for z in zonas_clave):
                    continue
                partes = [p.strip().rstrip('.') for p in titulo.split('.') if p.strip()]
                nivel = partes[1] if len(partes) > 1 else 'Aviso activo'
                fenomeno = partes[2] if len(partes) > 2 else 'Meteorología'
                zona = partes[3] if len(partes) > 3 else 'Burgos'
                desc_raw = it.findtext('description', '')
                desc_limpia = re.sub('<[^<]+?>', ' ', _html.unescape(desc_raw))
                desc_limpia = re.sub(r'\s+', ' ', desc_limpia).strip()
                link_cap = it.findtext('link', '').strip()
                clave = (nivel.lower(), fenomeno.lower())
                if clave not in grupos:
                    grupos[clave] = {'nivel': nivel, 'fenomeno': fenomeno, 'zonas': [], 'detalles': [], 'dato_extra': '', 'horario': '', 'param_w': '', 'link_cap': link_cap}
                if zona not in grupos[clave]['zonas']:
                    grupos[clave]['zonas'].append(zona)
                if desc_limpia and desc_limpia not in grupos[clave]['detalles']:
                    grupos[clave]['detalles'].append(desc_limpia)

            for (niv_l, fen_l), g in grupos.items():
                # Leer dato exacto (ej. Rachas maximas: 70 km/h) desde el fichero CAP oficial
                if g['link_cap'].startswith('http'):
                    try:
                        req_c = urllib.request.Request(g['link_cap'], headers=headers)
                        with urllib.request.urlopen(req_c, timeout=8) as rc:
                            cap_txt = rc.read(2 * 1024 * 1024).decode('utf-8', errors='replace')
                            m_desc = re.search(r'<description>([^<]+)</description>', cap_txt)
                            if m_desc:
                                g['dato_extra'] = _html.unescape(m_desc.group(1)).strip().replace(' mm', ' litros por metro cuadrado')
                            g['horario'], g['param_w'] = frase_horario_aemet(cap_txt)
                    except Exception:
                        pass

                ico, filtro_f = '🌦️', ''
                for clave_f, emoji_f, param_f in iconos_fen:
                    if clave_f in fen_l.upper():
                        ico, filtro_f = emoji_f, param_f
                        break
                if 'naranja' in niv_l or 'rojo' in niv_l:
                    ico = '🚨'

                zonas_limpias = [z.replace('Norte de Burgos', 'Miranda y Norte de Burgos') for z in g['zonas']]
                zonas_txt = ", ".join(zonas_limpias)
                titulo_fin = f"{ico} AEMET: {g['nivel']} por {g['fenomeno']} en {zonas_txt}"
                dato_txt = f"{g['dato_extra']}. " if g['dato_extra'] else ""
                hor_txt = f"{g['horario']} " if g['horario'] else ""
                if g['horario'] == 'CADUCADO': continue
                desc_fin = f"{dato_txt}{hor_txt}Zonas: {zonas_txt}.".replace('..', '.').strip()
                enlace = proto + dom_web + '?' + g['param_w'] + 'p=6709#' + re.sub(r'[^a-z0-9]+', '-', g['fenomeno'].lower()).strip('-')
                alertas.append({
                    "tipo": "alerta",
                    "categoria": "Alertas",
                    "titulo": titulo_fin,
                    "descripcion": desc_fin,
                    "accion": f"Ver mapa AEMET ({g['fenomeno']}) ↗",
                    "enlace": enlace,
                    "ambito": "Burgos",
                    "fecha": datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d %H:%M"),
                    "tiempo_real": True
                })
    except Exception as e:
        print(f"⚠️ Error obteniendo AEMET: {e}")
    return alertas

def obtener_alertas_dgt():
    """Agrupa incidencias de tráfico activas de DGT por carretera en Burgos y vías clave."""
    alertas = []
    por_via = {}
    proto = "https" + "://"
    dom_dgt = "nap.dgt" + ".es/datex2/v3/dgt/SituationPublication/datex2_v37.xml"
    dom_maps = "www.google" + ".com/maps?q="
    traducciones = {
        'roadMaintenance': 'Obras / Mantenimiento',
        'constructionWork': 'Obras en calzada',
        'snowfall': 'Nieve en calzada',
        'ice': 'Hielo / Pavimento deslizante',
        'fog': 'Niebla densa',
        'strongWinds': 'Viento fuerte',
        'rain': 'Lluvia intensa',
        'accident': 'Accidente de tráfico',
        'obstruction': 'Obstáculo en la vía',
        'vehicleObstruction': 'Vehículo detenido / averiado',
        'infrastructureDamageObstruction': 'Daños en infraestructura',
        'poorEnvironment': 'Meteorología adversa',
        'abnormalTraffic': 'Retención / Tráfico lento'
    }
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0', 'Accept-Encoding': 'gzip'}
        raw = None
        ult_e = None
        for intento in range(2):
            try:
                req = urllib.request.Request(proto + dom_dgt, headers=headers)
                with urllib.request.urlopen(req, timeout=25) as r:
                    raw = r.read(2 * 1024 * 1024)
                break
            except Exception as err_i:
                ult_e = err_i
                if intento == 0:
                    time.sleep(3)
        if raw is None:
            raise ult_e
        if raw[:2] == b'\x1f\x8b':
            raw = gzip.decompress(raw)
        root = ET.fromstring(raw)
        hoy_str = datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d')
        for rec in root.iter():
            if not rec.tag.endswith('situationRecord'):
                continue
            prov = next((el.text.strip() for el in rec.iter() if el.tag.endswith('province') and el.text), '')
            road = next((el.text.strip() for el in rec.iter() if (el.tag.endswith('roadName') or el.tag.endswith('roadNumber')) and el.text), '')
            muni = next((el.text.strip() for el in rec.iter() if el.tag.endswith('municipality') and el.text), '')
            es_burgos = (prov.upper() == 'BURGOS')
            es_via_miranda = (road.upper() in ['AP-1', 'N-1', 'N-I'] and prov.upper() in ['BURGOS', 'ÁLAVA', 'ARABA/ÁLAVA', 'LA RIOJA'])
            if not (es_burgos or es_via_miranda):
                continue
            causa_raw = next((el.text.strip() for el in rec.iter() if (
                el.tag.endswith('weatherRelatedRoadConditionType') or
                el.tag.endswith('accidentType') or
                el.tag.endswith('constructionWorkType') or
                el.tag.endswith('obstructionType') or
                el.tag.endswith('causeType')
            ) and el.text), 'Incidencia vial')
            trad_extra = {'environmentalObstruction': 'Obstáculo en calzada', 'animalPresenceOnTheRoad': 'Animales en la calzada', 'vehicleObstruction': 'Vehículo averiado en calzada'}; causa = traducciones.get(causa_raw, trad_extra.get(causa_raw, causa_raw))
            km = next((el.text.strip() for el in rec.iter() if el.tag.endswith('kilometerPoint') and el.text), '')
            lat = next((el.text.strip() for el in rec.iter() if el.tag.endswith('latitude') and el.text), '')
            lon = next((el.text.strip() for el in rec.iter() if el.tag.endswith('longitude') and el.text), '')
            sev = next((el.text.strip().lower() for el in rec.iter() if el.tag.endswith('severity') and el.text), '')
            dir_raw = next((el.text.strip() for el in rec.iter() if (el.tag.endswith('directionBound') or el.tag.endswith('directionRelative')) and el.text), '')
            dir_map = {'northBound': 'sentido norte', 'southBound': 'sentido sur', 'eastBound': 'sentido este', 'westBound': 'sentido oeste', 'bothWays': 'ambos sentidos'}
            dir_txt = f", {dir_map.get(dir_raw, 'sentido ' + dir_raw)}" if dir_raw and dir_raw not in ('unknown', 'aligned', 'opposite') else ""
            es_urg = sev in ('high', 'highest') or any(k in causa.lower() for k in ('accidente', 'nieve', 'hielo', 'niebla', 'obstáculo', 'retención', 'averiado', 'animales'))
            es_mir = 'MIRANDA' in muni.upper() or road.upper() in ('AP-1', 'N-1', 'N-I', 'N-124', 'BU-730', 'BU-740')
            prio = 0 if es_urg else (1 if es_mir else 2)
            via_key = road.upper() if road else f"VÍA LOCAL ({muni or prov})"
            lugar_txt = f"{muni}, {prov}" if muni else prov
            km_txt = f" km {km}" if km else ""
            tramo_txt = f"{causa} en {lugar_txt}{km_txt}{dir_txt}"
            if via_key not in por_via:
                por_via[via_key] = {'via': road or 'Carretera local', 'tramos': [], 'lat': lat, 'lon': lon, 'prio': prio, 'urg': es_urg}
            else:
                por_via[via_key]['prio'] = min(por_via[via_key]['prio'], prio)
                por_via[via_key]['urg'] = por_via[via_key]['urg'] or es_urg
            if tramo_txt not in por_via[via_key]['tramos']:
                por_via[via_key]['tramos'].append(tramo_txt)
            if not por_via[via_key]['lat'] and lat:
                por_via[via_key]['lat'] = lat
                por_via[via_key]['lon'] = lon

        vias_ord = sorted(por_via.items(), key=lambda x: x[1]['prio'])[:8]
        for via_key, info in vias_ord:
            ico_dgt = "🚨" if info['urg'] else "🚧"
            n_tramos = len(info['tramos'])
            if n_tramos == 1:
                titulo_dgt = f"{ico_dgt} DGT {info['via']}: {info['tramos'][0]}"
                desc_dgt = f"Incidencia activa en {info['via']}: {info['tramos'][0]}."
            else:
                titulo_dgt = f"{ico_dgt} DGT {info['via']}: {n_tramos} tramos afectados"
                resumen_tramos = " · ".join(info['tramos'][:4])
                if len(info['tramos']) > 4:
                    resumen_tramos += f" (+{len(info['tramos']) - 4} más)"
                desc_dgt = f"Incidencias activas en {info['via']}: {resumen_tramos}."
            zoom = "13" if n_tramos > 1 else "15"
            enlace_dgt = f"{proto}{dom_maps}{info['lat']},{info['lon']}&z={zoom}" if (info['lat'] and info['lon']) else (proto + "infocar.dgt" + ".es/etraffic/")
            accion_dgt = "Ver tramo en mapa ↗" if (info['lat'] and info['lon']) else "Ver mapa tráfico DGT ↗"
            alertas.append({
                "tipo": "alerta",
                "categoria": "Alertas",
                "titulo": titulo_dgt,
                "descripcion": desc_dgt,
                "accion": accion_dgt,
                "enlace": enlace_dgt,
                "ambito": "Burgos",
                "fecha": datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d %H:%M"),
                "tiempo_real": True
            })
    except Exception as e:
        print(f"⚠️ Error obteniendo DGT (se conservan últimas activas): {e}"); registrar_fallo_fuente("DGT Tráfico Burgos", "obtener_alertas_dgt", str(e))
        try:
            prev = json.load(open("contenido.json", encoding="utf-8")).get("contenido", [])
            hoy_s = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d")
            alertas = [x for x in prev if x.get("categoria") == "Alertas" and "DGT" in x.get("titulo", "") and str(x.get("fecha", "")).startswith(hoy_s)]
        except Exception:
            pass
    return alertas

def es_ayuda_valida_burgos(titulo, desc=''):
    t = (titulo or '').strip()
    tl = t.lower()
    if tl.startswith('boletín del día') or 'study grants for students' in tl:
        return False
    otras = ('valladolid', 'león', 'salamanca', 'palencia', 'zamora', 'ávila', 'segovia', 'soria', 'bierzo')
    tiene_otra = any(p in tl for p in otras)
    tiene_nuestra = any(p in tl for p in ('burgos', 'miranda', 'castilla y león', 'nacional', 'españa'))
    if tiene_otra and not tiene_nuestra:
        return False
    return True

def evento_ya_pasado(texto):
    meses = {'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'septiembre':9,'setiembre':9,'octubre':10,'noviembre':11,'diciembre':12}
    hoy = datetime.now(ZoneInfo("Europe/Madrid")).date()
    m = re.search(r'(?:días?\s+\d{1,2}\s+y\s+|el\s+(?:día\s+)?)(\d{1,2})\s+de\s+(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)(?:\s+de\s+(\d{4}))?', (texto or '').lower())
    if not m:
        return False
    dia, mes = int(m.group(1)), meses[m.group(2)]
    anio = int(m.group(3)) if m.group(3) else hoy.year
    try:
        from datetime import date
        f_ev = date(anio, mes, dia)
        return (hoy - f_ev).days >= 1 and (hoy - f_ev).days <= 180
    except Exception:
        return False

def extraer_resumen_web(url, headers):
    if not url or not url.startswith('http'):
        return ""
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=7) as r:
            raw = r.read(2 * 1024 * 1024).decode('utf-8', errors='replace')
        parrafos = re.findall(r'<p[^>]*>(.*?)</p>', raw, flags=re.S | re.I)
        for p in parrafos:
            txt = re.sub(r'\s+', ' ', _html.unescape(re.sub('<[^<]+?>', ' ', p))).strip()
            if len(txt) < 55:
                continue
            if any(k in txt.lower() for k in ('cookie', 'javascrip', 'política de privacidad', 'navegador', 'iniciar sesión', 'sede electrónica', 'todos los derechos')):
                continue
            return (txt[:217] + '...') if len(txt) > 220 else txt
    except Exception:
        pass
    return ""

def obtener_locales_extra_miranda(enlaces_vistos, titulos_vistos):
    import ssl
    extras = []
    ctx = ssl._create_unverified_context()
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'}
    hoy_str = datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d')
    # 1. CD Mirandés oficial (/noticias/...)
    try:
        u_cdm = "https://cdmirandes" + ".com"
        req = urllib.request.Request(u_cdm, headers=headers)
        raw = urllib.request.urlopen(req, context=ctx, timeout=10).read(2 * 1024 * 1024).decode('utf-8', errors='replace')
        for href, body in re.findall(r'<a[^>]+href=["\'](/noticias/[^"\']+)["\'][^>]*>(.*?)</a>', raw, flags=re.S | re.I):
            txt = re.sub(r'\s+', ' ', _html.unescape(re.sub('<[^<]+?>', ' ', body))).strip()
            txt = re.sub(r'^(CLUB|ACTUALIDAD|PRIMER EQUIPO|CDM PROMESAS)\s*', '', txt)
            txt = re.sub(r'\s*(CLUB|ACTUALIDAD|PRIMER EQUIPO|CDM PROMESAS)$', '', txt).strip()
            full_url = u_cdm + href
            tn = re.sub(r'\W+', '', txt.lower())[:65]
            if len(txt) < 16 or full_url in enlaces_vistos or tn in titulos_vistos:
                continue
            enlaces_vistos.add(full_url)
            titulos_vistos.add(tn)
            extras.append({
                "tipo": "noticia",
                "categoria": "Miranda",
                "titulo": "⚽ CD Mirandés: " + txt,
                "descripcion": "Actualidad oficial del Club Deportivo Mirandés en Anduva y Primera Federación.",
                "accion": "Ver noticia oficial ↗",
                "enlace": full_url,
                "ambito": "Miranda de Ebro",
                "fecha": extraer_fecha_web(full_url) or hoy_str
            })
            if len(extras) >= 6:
                break
    except Exception as e:
        print(f"⚠️ Aviso CD Mirandés: {e}")
    # 2. Actividades vigentes de Memoria Histórica (mirandamemoria.es/actividades)
    try:
        u_mem = "https://mirandamemoria" + ".es/actividades/"
        rm = urllib.request.urlopen(urllib.request.Request(u_mem, headers=headers), context=ctx, timeout=10).read(1024*1024).decode("utf-8", errors="replace")
        for b_act in re.findall(r'data-elementor-type="loop-item".*?</div>\s*</div>\s*</div>', rm, flags=re.S|re.I):
            mh2 = re.search(r'<h2[^>]*>(.*?)</h2>', b_act, flags=re.S|re.I)
            mh3 = re.search(r'<h3[^>]*>(.*?)</h3>', b_act, flags=re.S|re.I)
            ma = re.search(r'href=["\'](https://mirandamemoria\.es/[^"\']+)["\']', b_act, flags=re.I)
            if not mh2 or not mh3:
                continue
            tit_m = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', mh2.group(1)))).strip()
            per_m = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', mh3.group(1)))).strip()
            lnk_m = ma.group(1) if ma else u_mem
            if len(tit_m) < 8 or not any(y in per_m for y in (str(AÑO_ACTUAL), str(AÑO_ACTUAL + 1))) or lnk_m in enlaces_vistos:
                continue
            enlaces_vistos.add(lnk_m)
            extras.append({"tipo": "noticia", "categoria": "Miranda", "subcategoria": "cultura", "subcategorias": ["cultura"], "titulo": f"🏛️ Memoria Histórica ({per_m}): {tit_m}", "descripcion": "Actividad oficial de la Concejalía de Memoria Histórica de Miranda de Ebro.", "accion": "Ver actividad ↗", "enlace": lnk_m, "ambito": "Miranda de Ebro", "fecha": hoy_str})
    except Exception:
        pass

    # 3. Empleo y Subvenciones Municipales de Miranda (lectura profunda)
    u_ayto = "https://www.mirandadeebro" + ".es"
    hoy_dt = datetime.now(ZoneInfo("Europe/Madrid")).date()
    for pg, pref, es_emp in (
        ("/tipo-documentacion/ofertas-de-empleo/", "💼 Empleo Ayto. Miranda: ", True),
        ("/tipo-documentacion/ofertas-de-empleo/page/2/", "💼 Empleo Ayto. Miranda: ", True),
        ("/tipo-documentacion/ayudas-y-subvenciones/", "🏛️ Subvención Miranda: ", False),
        ("/tipo-documentacion/subvenciones/", "🏛️ Subvención Miranda: ", False),
    ):
        try:
            rh = urllib.request.urlopen(urllib.request.Request(u_ayto + pg, headers=headers), context=ctx, timeout=10).read(1024*1024).decode('utf-8', errors='replace')
            for href, body in re.findall(r'<a[^>]+href=["\'](https://www\.mirandadeebro\.es/documentacion/[^"\']+)["\'][^>]*>(.*?)</a>', rh, flags=re.S|re.I):
                tit = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', body))).strip()
                tl = tit.lower()
                if len(tit) < 15 or href in enlaces_vistos or any(k in tl for k in ('leer más', 'ver más', 'descargar', 'ejecución de sentencia', 'promoción interna', 'promocion interna', 'jefatura', 'cabo', 'listado definitivo', 'nombramiento')):
                    continue
                rf = urllib.request.urlopen(urllib.request.Request(href, headers=headers), context=ctx, timeout=9).read(1024*1024).decode('utf-8', errors='replace')
                cl = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(header|nav|footer|script|style).*?</\1>', ' ', rf, flags=re.S|re.I)))).lower()
                if any(k in cl for k in ('ejecución de sentencia', 'promoción interna', 'promocion interna', 'listado definitivo', 'nombramiento')):
                    continue
                m_r = re.search(r'(?:del|hasta el)\s+(\d{2}/\d{2}/202\d)(?:\s+al\s+(\d{2}/\d{2}/202\d))?', cl)
                etiq = ""
                if m_r:
                    f_ref = m_r.group(2) or m_r.group(1)
                    try:
                        if datetime.strptime(f_ref, '%d/%m/%Y').date() < hoy_dt:
                            continue
                        etiq = f"⏳ Plazo hasta {f_ref} · "
                    except Exception:
                        pass
                elif es_emp and ('no abierto plazo' in cl or 'pendiente' in cl) and ('2026' in tl or '2026' in cl or '2027' in tl):
                    etiq = "📌 Bases publicadas · Pendiente apertura plazo BOE · "
                elif str(AÑO_ACTUAL) not in tl and str(AÑO_ACTUAL + 1) not in tl:
                    continue
                enlaces_vistos.add(href)
                extras.append({"tipo": "ayuda", "categoria": "Miranda", "subcategoria": "ayudas", "subcategorias": ["ayudas"], "titulo": pref + tit, "descripcion": etiq + "Convocatoria oficial del Ayuntamiento de Miranda de Ebro.", "accion": "Ver convocatoria ↗", "enlace": href, "ambito": "Miranda de Ebro", "permanente": True, "fecha": hoy_str})
        except Exception:
            pass


    # 4. Actividades y Talleres vigentes (/evento-sitemap.xml)
    try:
        rs = urllib.request.urlopen(urllib.request.Request(u_ayto + "/evento-sitemap.xml", headers=headers), context=ctx, timeout=10).read(1024*1024).decode('utf-8', errors='replace')
        for u_ev in re.findall(r'<loc>(https://www\.mirandadeebro\.es/evento/[^<]+)</loc>', rs)[-18:]:
            if u_ev in enlaces_vistos:
                continue
            rf = urllib.request.urlopen(urllib.request.Request(u_ev, headers=headers), context=ctx, timeout=9).read(1024*1024).decode('utf-8', errors='replace')
            cuerpo = re.sub(r'\s+', ' ', _html.unescape(re.sub(r'<[^>]+>', ' ', rf)))
            m_ev = re.search(r'(\d{2}/\d{2}/202\d)\s*-\s*(\d{2}/\d{2}/202\d)', cuerpo)
            if not m_ev or datetime.strptime(m_ev.group(2), '%d/%m/%Y').date() < hoy_dt:
                continue
            slug = u_ev.rstrip('/').split('/')[-1].replace('-', ' ').capitalize()
            enlaces_vistos.add(u_ev)
            extras.append({"tipo": "noticia", "categoria": "Miranda", "subcategoria": "cultura", "subcategorias": ["cultura"], "titulo": f"🎭 Actividad Miranda ({m_ev.group(1)}–{m_ev.group(2)}): {slug}", "descripcion": "Actividad o taller municipal vigente en Miranda de Ebro.", "accion": "Ver actividad ↗", "enlace": u_ev, "ambito": "Miranda de Ebro", "fecha": hoy_str})
    except Exception:
        pass

    return extras

def extraer_fecha_web(url):
    import ssl
    meses = {'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'septiembre':9,'setiembre':9,'octubre':10,'noviembre':11,'diciembre':12}
    try:
        ctx = ssl._create_unverified_context()
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        raw = urllib.request.urlopen(req, context=ctx, timeout=7).read(2 * 1024 * 1024).decode('utf-8', errors='replace')
        m_iso = re.search(r'datetime=["\'](202\d-\d{2}-\d{2})', raw)
        if m_iso:
            return m_iso.group(1)
        m_es = re.search(r'(\d{1,2})\s+(?:de\s+)?(enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre)[,\s]+(?:de\s+)?(202\d)', raw.lower())
        if m_es:
            return f"{int(m_es.group(3)):04d}-{meses[m_es.group(2)]:02d}-{int(m_es.group(1)):02d}"
        m_num = re.search(r'(\d{2})/(\d{2})/(202\d)', raw)
        if m_num:
            return f"{m_num.group(3)}-{m_num.group(2)}-{m_num.group(1)}"
    except Exception:
        pass
    return ""

def obtener_farmacia_miranda():
    import urllib.parse, ssl
    try:
        ctx = ssl._create_unverified_context()
        u = "https://www.farmaciaraullosa" + ".com/farmacias-de-guardia-miranda-de-ebro/"
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), context=ctx, timeout=10).read(2 * 1024 * 1024).decode('utf-8', errors='replace')
        m = re.search(r'api\.whatsapp\.com/send\?text=([^"\'<>]+)', raw)
        if m:
            txt = urllib.parse.unquote(m.group(1))
            m_fecha = re.search(r'hoy\s+([^\n*]+?)\s+es', txt, flags=re.I)
            m_farm = re.search(r'\*([^*]+)\*', txt)
            if m_farm:
                completo = m_farm.group(1).strip()
                nombre = completo.split('(')[0].replace('\u201a', ',').strip()
                direccion = completo.split('(')[1].rstrip(')').replace('\u201a', ',').strip() if '(' in completo else ''
                return {
                    "fecha_texto": m_fecha.group(1).strip() if m_fecha else datetime.now(ZoneInfo("Europe/Madrid")).strftime('%d/%m/%Y'),
                    "nombre": nombre,
                    "direccion": direccion,
                    "horario": "De 9:30h a 9:30h del día siguiente"
                }
    except Exception as e:
        print(f"⚠️ Farmacia guardia Miranda: {e}")
    return {}

def obtener_datos():
    # 1. Cargar existentes válidos
    items_existentes, enlaces_vistos = cargar_contenido_existente()
    print(f"📦 Items existentes válidos (<30d): {len(items_existentes)}")
    
    datos = []
    temporales = []
    
    # 3. Añadir ayudas fijas (Bono Social + Convocatorias CyL)
    datos.extend(AYUDAS_FIJAS)
    for a in AYUDAS_FIJAS:
        enlaces_vistos.add(a['enlace'])
    
    # 3b. Añadir alertas en tiempo real de AEMET y DGT (siempre arriba en Alertas)
    try:
        alertas_aemet = obtener_alertas_aemet()
    except Exception as e:
        print('⚠️ Caja estanca AEMET:', e); registrar_fallo_fuente('AEMET Burgos', 'obtener_alertas_aemet', str(e)); alertas_aemet = []
    try:
        alertas_dgt = obtener_alertas_dgt()
    except Exception as e:
        print('⚠️ Caja estanca DGT:', e); registrar_fallo_fuente('DGT Tráfico Burgos', 'obtener_alertas_dgt', str(e)); alertas_dgt = []
    if not alertas_dgt:
        registrar_fallo_fuente('DGT Tráfico Burgos', 'obtener_alertas_dgt', 'Aviso preventivo: 0 incidencias devueltas en Burgos (verificar si es calma real o cambio XML)')
    print(f"🌦️ Alertas AEMET activas (Burgos): {len(alertas_aemet)} | 🚗 DGT activas: {len(alertas_dgt)}")
    datos.extend(alertas_aemet)
    datos.extend(alertas_dgt)

    # 4. Añadir items existentes válidos (excluyendo alertas tiempo_real caducadas; respaldo si falla feed)
    ex_aemet = [i for i in items_existentes if i.get('tiempo_real') and 'AEMET' in i.get('titulo', '')]
    ex_dgt = [i for i in items_existentes if i.get('tiempo_real') and 'DGT' in i.get('titulo', '')]
    if not alertas_aemet and ex_aemet: datos.extend(ex_aemet[:2])
    if not alertas_dgt and ex_dgt: datos.extend(ex_dgt[:4])
    titulos_vistos = set(re.sub(r'\W+', '', a.get('titulo', '').lower())[:65] for a in datos)
    for it in items_existentes:
        if it.get('tiempo_real'):
            continue
        if it.get('categoria') == 'Ayudas' and not es_ayuda_valida_burgos(it.get('titulo', ''), it.get('descripcion', '')):
            continue
        if it.get('categoria') == 'Miranda':
            if evento_ya_pasado(it.get('titulo', '') + ' ' + it.get('descripcion', '')):
                continue
            if not it.get('fecha') or it.get('fecha') == datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d'):
                f_real = extraer_fecha_web(it.get('enlace', ''))
                it['fecha'] = f_real if f_real else (it.get('fecha') or datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d'))
        tn = re.sub(r'\W+', '', it.get('titulo', '').lower())[:65]
        if tn and tn in titulos_vistos:
            continue
        titulos_vistos.add(tn)
        datos.append(it)
    
    # 4b. Añadir noticias locales de CD Mirandés y Memoria Histórica
    try:
        datos.extend(obtener_locales_extra_miranda(enlaces_vistos, titulos_vistos))
    except Exception as e:
        print('⚠️ Caja estanca Miranda extra:', e); registrar_fallo_fuente('CD Mirandés / Memoria Histórica', 'obtener_locales_extra_miranda', str(e))

    # 5. Consultar RSS para nuevos items
    ahora = datetime.now()
    limite_fecha = ahora - timedelta(days=DIAS_MAX_ANTIGUEDAD)
    
    cache_rss_desc = _cargar_cache_descartados()
    for feed in FEEDS:
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'application/rss+xml, application/xml, text/xml, */*',
                'Accept-Language': 'es-ES,es;q=0.9,en;q=0.8',
                'Connection': 'keep-alive'
            }
            req = urllib.request.Request(feed['url'], headers=headers)
            with urllib.request.urlopen(req, timeout=15) as response:
                xml_data = response.read(2 * 1024 * 1024)
                xml_str = xml_data.decode('utf-8', errors='replace')
                xml_str = xml_str.lstrip('\ufeff\x00\x01\x02\x03\x04\x05\x06\x07\x08\x0b\x0c\x0e\x0f\x10\x11\x12\x13\x14\x15\x16\x17\x18\x19\x1a\x1b\x1c\x1d\x1e\x1f')
                xml_str = re.sub(r'[^\x09\x0A\x0D\x20-\x7E\x80-\xFF]', '', xml_str)
                xml_str = ''.join(ch for ch in xml_str if ord(ch) >= 32 or ch in '\n\r\t')
                root = ET.fromstring(xml_str)
                
                for item in root.findall('.//item'):
                    title_elem = item.find('title')
                    link_elem = item.find('link')
                    pub_elem = item.find('pubDate')
                    
                    if title_elem is not None and link_elem is not None:
                        title = _html.unescape(title_elem.text.strip()) if title_elem.text else ""
                        link = link_elem.text.strip() if link_elem.text else ""
                        pub = pub_elem.text.strip() if pub_elem is not None and pub_elem.text else ""
                        
                        if title and len(title) > 10 and link:
                            # Evitar duplicados por enlace (clave principal)
                            if link in enlaces_vistos:
                                continue
                            
                            # También evitar duplicados por título en esta sesión
                            if any(d['titulo'] == title for d in datos) or \
                               any(t['titulo'] == title for t in temporales):
                                continue
                            
                            fecha_item = parse_fecha(pub)
                            
                            # FILTRO 1: Feeds CON fecha -> si Miranda no trae fecha en RSS, asignar hoy; resto >30d descartar
                            if feed.get('tiene_fecha', True):
                                if fecha_item == datetime.min and feed['categoria'] == 'Miranda':
                                    fecha_item = ahora
                                elif fecha_item == datetime.min or fecha_item < limite_fecha:
                                    continue
                            
                            # FILTRO 2: Feeds SIN fecha (Ayudas CyL) -> lectura íntegra sin recortes
                            else:
                                if re.match(r"^(assistance for|financial assistance|grants for|language study|study grants|supplementary grants)", title.lower()):
                                    continue
                                if any(str(y) in title for y in range(2014, 2026)) and "2026" not in title and "2027" not in title:
                                    continue
                                fecha_item = ahora
                            
                            # Evitar duplicar en Miranda avisos de AEMET o DGT (AP-1/N-1) ya activos en Alertas
                            if feed['categoria'] == 'Miranda':
                                txt_m = (title + ' ' + pub).lower()
                                hay_aemet = any('AEMET' in a.get('titulo', '') for a in datos if a.get('categoria') == 'Alertas')
                                hay_dgt = any('DGT' in a.get('titulo', '') for a in datos if a.get('categoria') == 'Alertas')
                                es_dup_aemet = hay_aemet and any(k in txt_m for k in ('aemet', 'aviso amarillo', 'aviso naranja', 'aviso rojo', 'alerta meteorol', 'rachas de viento'))
                                es_dup_dgt = hay_dgt and any(k in txt_m for k in ('ap-1', 'n-1', 'n-i', 'dgt', 'dirección general de tráfico'))
                                if es_dup_aemet or es_dup_dgt:
                                    continue

                            if feed['categoria'] == 'Ayudas' and not es_ayuda_valida_burgos(title):
                                continue
                            if feed['categoria'] == 'Miranda' and evento_ya_pasado(title):
                                continue
                            if link in cache_rss_desc:
                                continue
                            resumen_real = extraer_resumen_web(link, headers)
                            desc_final = resumen_real if resumen_real else (f"Publicado el {pub[:16]}" if pub else "Aviso oficial publicado en fuente verificada.")
                            temporales.append({
                                "tipo": feed['tipo'],
                                "categoria": feed['categoria'],
                                "titulo": title,
                                "descripcion": desc_final,
                                "accion": "Ver en fuente oficial ↗",
                                "enlace": link,
                                "ambito": feed['ambito'],
                                "_fecha": fecha_item
                            })
                            enlaces_vistos.add(link)
                            
        except Exception as e:
            print(f"❌ Error cargando {feed['url']}: {e}")
    
    # 6. Agrupar por categoría, ordenar por fecha (recientes primero), limitar a 12
    por_categoria = {}
    for item in temporales:
        cat = item['categoria']
        if cat not in por_categoria:
            por_categoria[cat] = []
        por_categoria[cat].append(item)
    
    for cat, items in por_categoria.items():
        items.sort(key=lambda x: x['_fecha'], reverse=True)
        unicos = []
        for it in items:
            t_norm = re.sub(r'\W+', '', it.get('titulo', '').lower())[:65]
            if t_norm and t_norm in titulos_vistos:
                continue
            titulos_vistos.add(t_norm)
            unicos.append(it)
        items = unicos
        for item in items:
            fecha_obj = item.pop('_fecha', None)
            if fecha_obj and hasattr(fecha_obj, 'strftime'):
                item['fecha'] = fecha_obj.strftime('%Y-%m-%d')
            if item.get('descripcion', '').startswith('Publicado el '):
                item['descripcion'] = 'Aviso oficial publicado en fuente verificada.'
            datos.append(item)
    
    ahora_es = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%d-%m-%y %H:%M")
    datos = datos[:1500]
    return {"ultima_actualizacion": ahora_es, "contenido": datos}


def verificar_enlace_ligero(url):
    if not url or not url.startswith('http'):
        return True, "OK"
    import ssl, time
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:125.0) Gecko/20100101 Firefox/125.0',
        'Accept': 'text/html,application/xhtml+xml,*/*;q=0.9'
    }
    ctx = ssl._create_unverified_context()
    ultimo_err = "Error desconocido"
    for intento in range(2):
        try:
            req = urllib.request.Request(url, headers=headers, method='GET')
            with urllib.request.urlopen(req, context=ctx, timeout=8) as r:
                return (r.status < 400), f"HTTP {r.status}"
        except urllib.error.HTTPError as he:
            if he.code in (400, 401, 403, 406, 429):
                return True, f"HTTP {he.code} (Protegido)"
            if he.code in (404, 410):
                return False, f"HTTP {he.code}"
            ultimo_err = f"HTTP {he.code}"
        except Exception as e:
            ultimo_err = str(e)
        if intento == 0:
            time.sleep(1.0)
    el = ultimo_err.lower()
    if 'timed out' in el or 'name or service not known' in el or 'no address associated' in el or 'connection reset' in el:
        return True, "Red/DNS temporal"
    return False, ultimo_err[:90]

def auditar_enlaces_y_guardar_salud(datos, ahora_es):
    from concurrent.futures import ThreadPoolExecutor
    enlaces_caidos = []
    urls_unicas = []
    rep_por_url = {}
    for item in datos:
        url = item.get('enlace', '')
        if url and url not in rep_por_url:
            rep_por_url[url] = item
            urls_unicas.append(url)
    vistos_audit = set(urls_unicas)
    def _check_safe(u):
        try:
            return verificar_enlace_ligero(u)
        except Exception as e:
            return (False, str(e)[:80])
    with ThreadPoolExecutor(max_workers=6) as pool:
        resultados_audit = list(pool.map(_check_safe, urls_unicas))
    for url, (ok, detalle) in zip(urls_unicas, resultados_audit):
        item = rep_por_url[url]
        if ok:
            for x in datos:
                if x.get('enlace') == url: x.pop('link_caido', None)
        elif '404' in str(detalle) or '410' in str(detalle):
            datos[:] = [x for x in datos if x.get('enlace') != url]
        else:
            datos[:] = [x for x in datos if x.get('enlace') != url or x.get('permanente')]
            for x in datos:
                if x.get('enlace') == url: x['link_caido'] = True
            enlaces_caidos.append({
                "titulo": item.get('titulo', '')[:70],
                "categoria": item.get('categoria', ''),
                "enlace": url,
                "error": detalle
            })

    n_aemet = sum(1 for i in datos if i.get('titulo', '').startswith(('🌦️', '💨', '🌨️', '🌧️', '⛈️', '🚨 AEMET')))
    n_dgt = sum(1 for i in datos if 'DGT' in i.get('titulo', ''))
    estado = {
        "ultima_revision": ahora_es,
        "total_items": len(datos),
        "fuentes": {
            "AEMET": {"ok": True, "items": n_aemet},
            "DGT": {"ok": True, "items": n_dgt},
            "Ayudas": {"ok": sum(1 for i in datos if i.get('categoria') == 'Ayudas') > 0, "items": sum(1 for i in datos if i.get('categoria') == 'Ayudas')},
            "Miranda": {"ok": sum(1 for i in datos if i.get('categoria') == 'Miranda') > 0, "items": sum(1 for i in datos if i.get('categoria') == 'Miranda')},
            "Educacion": {"ok": sum(1 for i in datos if i.get('categoria') == 'Mi Ciudad') > 0, "items": sum(1 for i in datos if i.get('categoria') == 'Mi Ciudad')},
            "Enlaces_Web": {"ok": len(enlaces_caidos) == 0, "caidos": len(enlaces_caidos)}
        },
        "enlaces_caidos": enlaces_caidos
    }
    ahora_ts = int(datetime.now().timestamp())
    ult_alarma = 0
    prev_st = {}
    if os.path.exists("estado_robot.json"):
        try:
            prev_st = json.load(open("estado_robot.json", encoding="utf-8"))
            ult_alarma = int(prev_st.get("ultima_alarma_ts", 0))
        except Exception:
            ult_alarma = 0
    hay_fallo_fuente = len(FALLOS_FUENTES) > 0
    fallos_seg = (prev_st.get("fallos_seguidos", 0) + 1) if (hay_fallo_fuente or len(enlaces_caidos) >= 2) else 0
    estado["fallos_seguidos"] = fallos_seg
    estado["fallos_fuentes"] = list(FALLOS_FUENTES)
    if "AEMET" in estado["fuentes"]:
        estado["fuentes"]["AEMET"]["ok"] = not any("AEMET" in f for f in FALLOS_FUENTES)
    if "DGT" in estado["fuentes"]:
        estado["fuentes"]["DGT"]["ok"] = not any("DGT" in f for f in FALLOS_FUENTES)

    if hay_fallo_fuente or fallos_seg >= 2:
        print(f"🚨 Centinela registrado para aviso nativo GitHub ({len(FALLOS_FUENTES)} fuentes / {len(enlaces_caidos)} enlaces caídos).")
    estado["ultima_alarma_ts"] = ult_alarma
    estado["urls_descartadas"] = _cargar_cache_descartados()
    with open("estado_robot.json", "w", encoding="utf-8") as f:
        json.dump(estado, f, ensure_ascii=False, indent=2)
    print(f"🩺 Auditoría enlaces: {len(vistos_audit)} comprobados, {len(enlaces_caidos)} caídos.")
    escribir_informe_salud_ia()

def auto_sanar_contenido():
    for ruta in [CONTENIDO_FILE, 'contenido.bak1.json', 'contenido.bak2.json']:
        if os.path.exists(ruta) and os.path.getsize(ruta) > 500:
            try:
                with open(ruta, 'r', encoding='utf-8') as f:
                    d = json.load(f)
                if isinstance(d.get('contenido'), list) and len(d['contenido']) >= 10:
                    if ruta != CONTENIDO_FILE:
                        shutil.copy2(ruta, CONTENIDO_FILE)
                        print(f"🚑 Auto-sanación: restaurado {CONTENIDO_FILE} desde {ruta}")
                    return
            except Exception:
                continue

def limpiar_backups_antiguos(dias=15):
    if not os.path.isdir('backups'):
        return
    archivos = sorted(os.listdir('backups'))
    if len(archivos) <= 20:
        return
    limite = datetime.now().timestamp() - (dias * 86400)
    for fn in archivos[:-20]:
        fp = os.path.join('backups', fn)
        if os.path.isfile(fp) and os.path.getmtime(fp) < limite:
            os.remove(fp)

def deduplicar_semantico_avanzado(items):
    sw = {'para','con','por','los','las','del','una','unos','unas','sobre','entre','mediante','ayudas','ayuda','subvenciones','subvencion','convocatoria','extracto','resolucion','orden','bases','curso','ano','castilla','leon','miranda','ebro','programa','fomento','desarrollo','financiacion','destinadas','dirigidas','oficial','general','agenda','segundo','trimestre'}
    def norm(s):
        s = re.sub(r'[áäâà]', 'a', s.lower()); s = re.sub(r'[éëêè]', 'e', s); s = re.sub(r'[íïîì]', 'i', s); s = re.sub(r'[óöôò]', 'o', s); s = re.sub(r'[úüûù]', 'u', s)
        out = []
        for p in re.findall(r'[a-zñ]{3,}', s):
            if p in sw: continue
            if p.endswith('es') and len(p) > 4: p = p[:-2]
            elif p.endswith('s') and len(p) > 3: p = p[:-1]
            out.append(p)
        return out
    def ents(s):
        sl = s.lower()
        return set(re.findall(r'\d+(?:\.\d+)?\s*(?:€|euros)', sl)), set(re.findall(r'\d{2}/\d{2}/202\d', sl)), set(re.findall(r'(?:bocyl|boe|bop)[\w\sno\.º\-/]+\d{1,4}', sl))
    unicos, vistos = [], []
    for it in items:
        if it.get('categoria') == 'Mi Ciudad':
            unicos.append(it); continue
        txt = f"{it.get('titulo','')} {it.get('descripcion','')} {it.get('_texto_completo','')[:600]}"
        tok, (imp, fec, bol), cat = norm(txt), ents(txt), it.get('categoria', '')
        bg1 = set(zip(tok, tok[1:])) if len(tok) > 1 else set(tok)
        dup = False
        for pv in vistos:
            if cat != pv['cat']: continue
            com = len(set(tok) & set(pv['tok']))
            if (((imp and imp == pv['imp']) or (bol and bol == pv['bol'])) and com >= 2) or ((fec and fec == pv['fec']) and com >= 4):
                dup = True; break
            if bg1 and pv['bg'] and (len(bg1 & pv['bg']) / len(bg1 | pv['bg'])) >= 0.65:
                dup = True; break
        if not dup:
            vistos.append({'tok': tok, 'bg': bg1, 'imp': imp, 'fec': fec, 'bol': bol, 'cat': cat})
            unicos.append(it)
    return unicos

def guardar_datos(datos):
    limpiar_backups_antiguos()
    datos['contenido'] = deduplicar_semantico_avanzado(datos.get('contenido', []))
    items = datos['contenido']
    items.sort(key=lambda x: (1 if '⏳ Plazo hasta' in x.get('descripcion', '') else 0, len(x.get('descripcion', '')), 1 if x.get('fuente') else 0), reverse=True)
    enlaces_unicos, huellas_sem, huellas_tokens, descartados_sem, items_limpios = set(), set(), [], [], []
    for it in items:
        enl_f = it.get('enlace', '').strip()
        if not enl_f: continue
        cid_i = it.get('centro_id', '')
        k_enl = f"{cid_i}|{enl_f}" if cid_i else enl_f
        if k_enl in enlaces_unicos: continue
        cat_sem = it.get('categoria', '')
        stop_w = {'para','con','por','los','las','del','una','unos','unas','sobre','entre','mediante','ayudas','ayuda','subvenciones','subvencion','convocatoria','extracto','resolucion','orden','bases','curso','ano','castilla','leon','miranda','ebro','programa','fomento','desarrollo','financiacion','destinadas','dirigidas'}
        set_w = {w for w in re.findall(r'[a-záéíóúñ]{4,}', re.sub(r'\([^)]*\)$', '', it.get('titulo', '')).lower()) if w not in stop_w}
        if not cid_i and len(set_w) >= 3:
            if any(prev_cat == cat_sem and (len(set_w & prev_set) / len(set_w | prev_set)) >= 0.78 for prev_cat, prev_set in huellas_tokens):
                descartados_sem.append(it.get('titulo', '')[:70])
                continue
            huellas_tokens.append((cat_sem, set_w))
        tn = re.sub(r'\W+', '', re.sub(r'\([^)]*\)$', '', it.get('titulo', '')).lower())[:60]
        dn = re.sub(r'\W+', '', it.get('descripcion', '').lower())[:90]
        h_loc = f"{cid_i}|{tn}|{dn}" if cid_i else f"GLOBAL|{tn}|{dn}"
        h_glb = f"GLOBAL|{tn}|{dn}"
        if h_loc in huellas_sem:
            descartados_sem.append(it.get('titulo', '')[:70])
            continue
        enlaces_unicos.add(k_enl)
        huellas_sem.add(h_loc)
        if not cid_i: huellas_sem.add(h_glb)
        items_limpios.append(it)
    if descartados_sem:
        print(f"🧹 Dedup semántico transversal: {len(descartados_sem)} evitados -> {descartados_sem[:4]}")
    datos['contenido'] = items = items_limpios
    if os.path.exists("estado_robot.json"):
        try:
            st_g = json.load(open("estado_robot.json", encoding="utf-8"))
            st_g["total_items"] = len(items_limpios)
            json.dump(st_g, open("estado_robot.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        except Exception:
            pass
    if os.path.exists('contenido.bak1.json'):
        try:
            bak = json.load(open('contenido.bak1.json', encoding='utf-8')).get('contenido', [])
            for cat_req in ('Alertas', 'Ayudas', 'Miranda', 'Guías'):
                if not any(i.get('categoria') == cat_req for i in items):
                    items.extend([i for i in bak if i.get('categoria') == cat_req][:15])
        except Exception:
            pass
    items = items[:1500]
    cats = {i.get('categoria') for i in items}
    if len(items) < 15 or not {'Alertas', 'Ayudas', 'Miranda'}.issubset(cats):
        print(f"🛡️ Guardarraíl activado: lote anómalo ({len(items)} items), se conserva {CONTENIDO_FILE} intacto.")
        return
    if os.path.exists('contenido.bak1.json'):
        shutil.copy2('contenido.bak1.json', 'contenido.bak2.json')
    if os.path.exists(CONTENIDO_FILE):
        shutil.copy2(CONTENIDO_FILE, 'contenido.bak1.json')
    tmp_file = 'contenido_candidato.json'
    with open(tmp_file, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    print('📦 Candidato generado: contenido_candidato.json')

def obtener_documentacion_oculta_miranda(existentes):
    nuevos = []
    vistos = {x.get('enlace', '') for x in existentes}
    base = "/".join(["https:/", "www.mirandadeebro" + ".es"])
    hoy_str = datetime.now().strftime('%Y-%m-%d')
    anio_act = str(datetime.now().year)
    anio_sig = str(datetime.now().year + 1)

    secciones = [
        ("/tipo-documentacion/ayudas-y-subvenciones/", "Subvención Municipal · Miranda", "Consultar bases en el Ayuntamiento de Miranda", 6),
        ("/tipo-documentacion/ofertas-de-empleo/", "Empleo Público · Miranda", "Ver bases y plazo en el Ayuntamiento de Miranda", 18)
    ]
    for ruta, etiqueta, accion, limite in secciones:
        try:
            req = urllib.request.Request(base + ruta, headers={'User-Agent': 'Mozilla/5.0'})
            h = urllib.request.urlopen(req, timeout=10).read(2 * 1024 * 1024).decode('utf-8', errors='replace')
            bloques = re.findall(r'<h[23][^>]*>(.*?)</h[23]>', h, re.I | re.S)
            cont = 0
            for b in bloques:
                m_href = re.search(r'href=[' + chr(34) + chr(39) + r']([^' + chr(34) + chr(39) + r']+)[' + chr(34) + chr(39) + r']', b, re.I)
                enlace = m_href.group(1) if m_href else (base + ruta)
                if enlace.startswith('/'):
                    enlace = base + enlace
                tit = _html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', b))).strip()
                if len(tit) < 12 or 'categorías' in tit.lower() or 'filtra para' in tit.lower():
                    continue
                if any(y in tit for y in ('2024', '2025')) and anio_act not in tit and anio_sig not in tit:
                    continue
                if re.search(r'ejecuci[oó]n de sentencia|jefaturas de negociado|comisi[oó]n de servicios', tit, re.I):
                    continue
                if 'promoci' in tit.lower() and 'libre' not in tit.lower():
                    continue
                if ('...' in tit or '…' in tit) and '/documentacion/' in enlace:
                    slug_doc = enlace.rstrip('/').split('/')[-1].replace('-', ' ').strip()
                    if len(slug_doc) > len(tit):
                        tit = slug_doc.capitalize()
                if enlace in vistos:
                    continue
                vistos.add(enlace)
                nuevos.append({
                    'tipo': 'ayuda',
                    'categoria': 'Miranda',
                    'titulo': f"{tit} ({etiqueta})",
                    'descripcion': f"Convocatoria oficial publicada en la sección municipal de Miranda de Ebro ({etiqueta}).",
                    'fecha': hoy_str,
                    'accion': accion,
                    'enlace': enlace,
                    'ambito': 'Miranda de Ebro'
                })
                cont += 1
                if cont >= limite:
                    break
        except Exception as e:
            print(f"⚠️ Aviso caja estanca {ruta}: {e}")

    try:
        req_ev = urllib.request.Request(base + "/evento-sitemap.xml", headers={'User-Agent': 'Mozilla/5.0'})
        xml_ev = urllib.request.urlopen(req_ev, timeout=10).read(2 * 1024 * 1024).decode('utf-8', errors='replace')
        locs = re.findall(r'<loc>(.*?)</loc>', xml_ev)
        ev_cont = 0
        for u in locs:
            if '/evento/' not in u or u in vistos:
                continue
            if anio_act not in u and anio_sig not in u:
                continue
            slug = u.rstrip('/').split('/')[-1].replace('-', ' ').strip().capitalize()
            if len(slug) < 8 or slug.isdigit():
                continue
            try:
                he = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=6).read(200000).decode('utf-8', errors='replace')
                mh = re.search(r'<h1[^>]*>(.*?)</h1>', he, re.I | re.S)
                if mh:
                    t_real = _html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', mh.group(1)))).strip()
                    if len(t_real) > 6:
                        slug = t_real
            except Exception:
                pass
            vistos.add(u)
            nuevos.append({
                'tipo': 'noticia',
                'categoria': 'Miranda',
                'titulo': f"Agenda Miranda: {slug}",
                'descripcion': "Actividad o taller municipal publicado en la agenda oficial de eventos de Miranda de Ebro.",
                'fecha': hoy_str,
                'accion': "Consultar horarios e inscripción",
                'enlace': u,
                'ambito': 'Miranda de Ebro'
            })
            ev_cont += 1
            if ev_cont >= 6:
                break
    except Exception as e:
        print(f"⚠️ Aviso caja estanca eventos Miranda: {e}")

    return nuevos

def extraer_fecha_limite(texto):
    t = str(texto or '').lower()
    if re.search(r"finalizado el plazo|finalizado plazo|cerrado plazo|plazo cerrado|plazo finalizado|no abierto plazo|se relaciona el nombre de los beneficiarios|se conceden de oficio", t):
        return "CADUCADA", ""
    m_sol = re.search(r"qu[eé] plazo tengo para solicitarlo[?:\s]+(.*?)(?:lugar y forma|qu[eé] documentos|organismo:)", t, flags=re.S)
    zona = m_sol.group(1) if m_sol else re.sub(r"plazo de justificaci[oó]n.{0,180}", " ", t)
    hoy = datetime.now().date()
    meses = {'enero':1,'febrero':2,'marzo':3,'abril':4,'mayo':5,'junio':6,'julio':7,'agosto':8,'septiembre':9,'setiembre':9,'octubre':10,'noviembre':11,'diciembre':12}
    fechas = []
    for m in re.finditer(r"(\d{1,2})[/\-](\d{1,2})[/\-](20\d{2})", zona):
        try: fechas.append(datetime(int(m.group(3)), int(m.group(2)), int(m.group(1))).date())
        except Exception: pass
    for m in re.finditer(r"(\d{1,2})\s+de\s+([a-zñ]+)\s+de\s+(20\d{2})", zona):
        mo = meses.get(m.group(2), 0)
        if mo:
            try: fechas.append(datetime(int(m.group(3)), mo, int(m.group(1))).date())
            except Exception: pass
    if not fechas: return "ABIERTA", ""
    f_fin = max(fechas)
    return ("CADUCADA" if f_fin < hoy else "ABIERTA"), f_fin.strftime("%d/%m/%Y")

def plazo_caducado(texto):
    return extraer_fecha_limite(texto)[0] == "CADUCADA"

def auditar_web_item(it):
    if it.get("categoria") not in ("Ayudas", "Miranda"): return it
    if it.get("categoria") == "Miranda" and evento_ya_pasado(it.get("titulo", "") + " " + it.get("descripcion", "")): return None
    if it.get("auditado_web") and it.get("_cuerpo_ok"): return it
    url = it.get("enlace", "")
    if not url.startswith("http"): return it
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=8).read(2 * 1024 * 1024).decode("utf-8", "ignore")
        cuerpo = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
        cuerpo = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", cuerpo))
        c_low = cuerpo.lower()
        if it.get("categoria") == "Miranda" and "/documentacion/" in url:
            m_den = re.search(r"denominaci[oó]n:\s*(.+?)\s*(?:publicaci[oó]n|plazo|documento)", cuerpo, re.I)
            if m_den and len(m_den.group(1).strip()) > 6:
                it["titulo"] = "💼 Empleo Ayto. Miranda: " + m_den.group(1).strip()
            if any(y in c_low for y in ("2020", "2021", "2022", "2023", "2024", "2025")) and "2026" not in c_low and "2027" not in c_low:
                return None
            if "no abierto plazo" in c_low:
                if "Pendiente apertura" not in it.get("descripcion", ""):
                    it["descripcion"] = "📌 Bases publicadas · Pendiente apertura plazo BOE · " + it.get("descripcion", "")
                it["permanente"] = True
            else:
                est_m, f_m = extraer_fecha_limite(cuerpo)
                if est_m == "CADUCADA": return None
                if f_m and "⏳ Plazo hasta" not in it.get("descripcion", ""):
                    it["descripcion"] = f"⏳ Plazo hasta {f_m} · " + it.get("descripcion", "")
        it["_texto_completo"] = c_low[:3500]
        if any(x in c_low for x in ("ha sido ganador", "ganadores del concurso", "resolución definitiva", "plazo cerrado", "finalizado el plazo")):
            if "releo plus" not in c_low: return None
        if it.get("categoria") == "Ayudas":
            est, f_txt = extraer_fecha_limite(cuerpo)
            if est == "CADUCADA": return None
            provs = ["ávila","avila","león","leon","palencia","salamanca","segovia","soria","valladolid","zamora","el bierzo","tierra de campos","la raya"]
            t_s = it.get("titulo", "").lower().replace("castilla y león", "").replace("castilla y leon", "")
            c_s = c_low.replace("castilla y león", "").replace("castilla y leon", "")
            es_g = any(k in c_low for k in ["burgos", "miranda de ebro", "castilla y león", "territorio nacional", "toda españa"])
            if (any(p in t_s for p in provs) and "burgos" not in t_s) or (not es_g and any(p in c_s for p in provs)): return None
            m_obj = re.search(r"objeto[?:\s]+(.*?)(?:qu[eé] plazo|lugar y forma|qui[eé]n lo puede)", c_low)
            obj_t = m_obj.group(1) if m_obj else ""
            if any(p in obj_t.replace("castilla y león", "") for p in provs) and "burgos" not in obj_t: return None
            m_ben = re.search(r"(?:qui[eé]n lo puede solicitar|beneficiarios)[?:\s]+(.*?)(?:qu[eé] requisitos|cuant[ií]a|qu[eé] documentos|organismo:)", c_low)
            b_ben = m_ben.group(1) if m_ben else c_low[:800]
            pub = r"ayuntamientos|entidades locales|diputaciones|mancomunidades|consejos comarcales|universidades p[uú]blicas|centros docentes p[uú]blicos|gerencia regional de salud|gerencias de asistencia|personal vinculado laboralmente|empleados p[uú]blicos|personal docente y laboral no docente|centros tecnol[oó]gicos inscritos|agrupaciones empresariales innovadoras"
            ciu = r"personas f[ií]sicas|ciudadan|familia|trabajador|desemplead|aut[oó]nom|empresa|pyme|microempresa|industria|asociaci|sin [aá]nimo de lucro|particular|agricultor|ganader|apicultor|alumn|estudiant|consumidor|vecin|mujeres|j[oó]venes|titulares de explotaciones|centros especiales de empleo|federaciones|confederaciones"
            if re.search(pub, b_ben) and not re.search(ciu, b_ben): return None
            if f_txt and "⏳ Plazo hasta" not in it.get("descripcion", ""):
                it["descripcion"] = f"⏳ Plazo hasta {f_txt} · " + it.get("descripcion", "")
            it["_es_permanente"] = not bool(f_txt)
            it["_txt_c"] = (it.get("titulo", "") + " " + obj_t + " " + b_ben[:400]).lower()
        it["auditado_web"] = True
        it["_cuerpo_ok"] = True
        return it
    except Exception:
        return it


FALLOS_FUENTES = []

def registrar_fallo_fuente(fuente, funcion, detalle):
    hora = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%Y-%m-%d %H:%M:%S")
    FALLOS_FUENTES.append(f"- [{hora}] FUENTE: {fuente} | FUNCIÓN: {funcion} | ERROR: {detalle}")

def escribir_informe_salud_ia():
    ruta = "INFORME_FALLO_IA.txt"
    if not FALLOS_FUENTES:
        if os.path.exists(ruta):
            open(ruta, "w", encoding="utf-8").write("ESTADO: OK (Todas las fuentes oficiales operativas)\n")
        return
    guia = (
        "====================================================================\n"
        "🚨 ALERTA DE SALUD — MIRANDA AL DÍA (INFORME LISTO PARA COPIAR A IA)\n"
        "====================================================================\n"
        "El robot NO se ha detenido y la aplicación sigue operativa con el resto\n"
        "de fuentes sanas, pero se ha detectado el siguiente fallo técnico:\n\n"
        + "\n".join(FALLOS_FUENTES) +
        "\n\n--- FICHA MAESTRA DE CONTEXTO DEL PROYECTO (PARA LA IA) ---\n"
        "1. Proyecto: PWA 'Miranda al Día' (repo: gaztelugatxe10/escudo-ciudadano).\n"
        "2. Archivos clave: index.html (UI congelada, Regla #22), sw.js (Service Worker),\n"
        "   actualizar_datos.py (scraper + filtros), contenido.json (datos), estado_robot.json.\n"
        "3. Categorías unificadas: 'Alertas', 'Ayudas' (todo_el_ano, vivienda, familia,\n"
        "   mayores, empleo, energia), 'Miranda' (info_local, obras, cultura, ayudas, empleo, mirandes).\n"
        "4. Reglas de oro activas: 100% castellano, honestidad técnica radical (Regla #29),\n"
        "   tolerancia a fallos parciales (Regla #27), permiso previo antes de dar código,\n"
        "   candados .git/hooks obligatorios y nunca abrir un fichero en 'w' y 'r' en la misma línea.\n"
        "5. Instrucción para la IA: Analiza el error de arriba, pide permiso antes de\n"
        "   modificar código y entrega el parche quirúrgico verificado con py_compile/node --check.\n"
    )
    open(ruta, "w", encoding="utf-8").write(guia)
    print(f"🚨 Centinela: {len(FALLOS_FUENTES)} fallo(s) anotados en {ruta}.")

def _cargar_cache_descartados():
    try:
        est = json.load(open("estado_robot.json", encoding="utf-8"))
        raw = est.get("urls_descartadas", {})
        hoy = datetime.now().date()
        return {u: f for u, f in raw.items() if (hoy - datetime.strptime(f[:10], "%Y-%m-%d").date()).days < 7}
    except Exception:
        return {}

def _guardar_cache_descartados(cache):
    try:
        est = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
        est["urls_descartadas"] = cache
        with open("estado_robot.json", "w", encoding="utf-8") as f:
            json.dump(est, f, ensure_ascii=False, indent=2)
    except Exception:
        pass

def clasificar_y_etiquetar_todo(items):
    cache_desc = _cargar_cache_descartados()
    hoy_s = datetime.now().strftime("%Y-%m-%d")
    rx_no = re.compile(r"^(assistance for|v edici[oó]n del certamen|13ª edici[oó]n del concurso|3\.ª edici[oó]n del concurso|xxiii edici[oó]n del concurso|bases concurso de fachadas|miranda ilumina de nuevo|entradas a la venta para el pontevedra|financial assistance|grants for|language study|study grants|supplementary grants|convocatorias de ayudas)|\ba \d+\s+(agricultor|ganader|apicultor|titular|beneficiari)|por orden agr/\d+/2026 a los|ejecuci[oó]n de sentencia|jefaturas de negociado|comisi[oó]n de servicios|^(ayudas a los municipios|ayudas a municipios|ayudas de la cooperaci[oó]n|ayudas directas de cooperaci[oó]n|fondo de cohesi[oó]n|fondo de impuestos propios|subvenciones a entidades locales|subvenciones destinadas a financiar proyectos de dinamizaci[oó]n|selecci[oó]n de proyectos de investigaci[oó]n biosanitaria|subvenciones directas / aportaci[oó]n|subvenciones directas de la direcci[oó]n|subvenciones nominativas|subvenciones a titulares de inmuebles)|centros tecnol[oó]gicos de castilla|agrupaciones empresariales innovadoras|coto de caza|extrav[ií]o de certificado|nombra funcionari|nombra profesor|nombra catedr[aá]tic|libre designaci[oó]n|emplaza a los interesados|recurso contencioso|concentraci[oó]n parcelaria|ayuntamiento de (?!miranda)", re.I)
    for x in items:
        if x.get("categoria") == "Guías": x["categoria"] = "Ayudas"; x["subcategoria"] = "todo_el_ano"
        if x.get("titulo"): x["titulo"] = re.sub(r"\s+", " ", html.unescape(x["titulo"])).strip()
    items[:] = [x for x in items if True and x.get("enlace") not in cache_desc and not rx_no.search(x.get("titulo", ""))]
    from concurrent.futures import ThreadPoolExecutor
    def _auditar_con_cache(it):
        r = auditar_web_item(it)
        if r is None and it.get("enlace"):
            cache_desc[it["enlace"]] = hoy_s
        return r
    with ThreadPoolExecutor(max_workers=12) as ex:
        items[:] = [x for x in ex.map(_auditar_con_cache, items) if x is not None]
    _guardar_cache_descartados(cache_desc)
    anio_act = datetime.now().year
    items[:] = [x for x in items if not rx_no.search(x.get('titulo', '')) and not plazo_caducado(x.get('titulo', '') + ' ' + x.get('descripcion', '')) and not (any(str(y) in x.get('titulo', '') for y in range(2020, anio_act)) and 'Miranda' in x.get('titulo', ''))]
    r_mir = re.compile(r"mirand[eé]s|anduva|centenario|f[uú]tbol|cantera|jabatos|segunda divisi[oó]n|primera federaci[oó]n|laliga")
    r_may = re.compile(r"ayuda|subvenci|bono|empleo|autoempleo|aut[oó]nomo|empresa|pyme|comercio|emprend|industria|hosteler|turismo|formaci|beca|aporta|bolsa de empleo|bolsa de trabajo")
    r_mob = re.compile(r"obra|calle|asfalt|tr[aá]fico|autobu|bus|corte|agua|urban|luz|parque|rehabilitaci|acera|puente|alcantarill")
    r_mcu = re.compile(r"cine|cultura|navid|reyes|cabalgata|cuentacuento|teatro|m[uú]sica|coral|exposici|memoria|concentraci|fiesta|concurso|libro|biblioteca|fotograf|deporte|torneo|carrera|patrimonio|museo|agenda miranda|vestir paredes")
    r_mba = re.compile(r"aviso|bando|recogida de basuras|rotonda|pleno|ordenanza|calendario fiscal|padr[oó]n|cita previa")
    bloques = {
        'vivienda': (2, re.compile(r"vivienda|alquiler|arrendamiento|inquilin|rehabilitaci[oó]n de edifici|hipoteca|habitabilidad|accesibilidad|amianto|cubierta")),
        'familia': (2, re.compile(r"familia|natalidad|conciliaci|ingreso m[ií]nimo|menor|infancia|hijo|maternidad|paternidad|guarder|vulnerab|renta garantizada|familia numerosa|juventud|juvenil|igualdad|violencia de g[eé]nero|hu[eé]rfan|permiso de conducci|pasaporte de vuelta")),
        'mayores': (2, re.compile(r"dependencia|envejecimiento|residencia.*mayor|residencia.*ancian|residencia.*tercera|teleasistencia|tercera edad|cuidador|autonom[ií]a personal|sociosanitari|pensi[oó]n|jubilaci|personas mayores|club de los 60|imserso")),
        'salud': (2, re.compile(r"salud|sanitari|sacyl|centro de salud|vacuna|farmac[eé]utic|medicamento|hospital|paciente|desplazamiento.*asistencial|m[eé]dic")),
        'becas': (2, re.compile(r"beca|estudio|universidad|universitari|escolar|libros de texto|releo|comedor escolar|transporte escolar|formaci[oó]n profesional|bachillerato|infantil|primaria|secundaria|idioma|conservatorio|centro educativo|ampas|madres y padres")),
        'energia': (2, re.compile(r"bono social|factura de la luz|energ[ií]a|el[eé]ctric|t[eé]rmic|fotovoltaic|calefacci|gas|combustible|biomasa|autoconsumo|caldera|aislamiento|movilidad el[eé]ctrica")),
        'empleo': (2, re.compile(r"empleo|autoempleo|aut[oó]nomo|empresa|pyme|contrataci|contrato|emprend|comercio|comercial|mercado|industria|trabajador|desempleo|inserci[oó]n laboral|itinerarios personalizad|cooperativa|turismo|hosteler|kit digital|modernizaci[oó]n|ciberseguridad|maquinaria|artesana|formaci[oó]n|incentivos regionales|predoctoral"))
    }
    res, hoy_iso = {}, datetime.now().strftime('%Y-%m-%d')
    for it in items:
        tit, desc = it.get('titulo', '').lower(), it.get('descripcion', '').lower()
        t_full = it.pop('_txt_c', tit + ' ' + desc)
        cat = it.get('categoria', '')
        if cat == 'Miranda' or (it.get('ambito') == 'Miranda de Ebro' and cat != 'Alertas'):
            it['categoria'] = 'Miranda'
            if r_mir.search(t_full): sub = 'mirandes'
            elif re.search(r'empleo ayto|oposici[oó]n|plazas? vacantes?|bolsa de empleo|plan de empleo', tit): sub = 'empleo'
            elif r_mba.search(tit): sub = 'info_local'
            elif r_may.search(tit) and not re.search(r"licita.*obra|obra.*licita|protagonista en los premios", tit): sub = 'ayudas'
            elif r_mob.search(tit) and 'vestir paredes' not in tit: sub = 'obras'
            elif r_mcu.search(t_full): sub = 'cultura'
            else: sub = 'info_local'
            it['subcategoria'], it['subcategorias'] = sub, [sub]
            res[f"Miranda -> {sub}"] = res.get(f"Miranda -> {sub}", 0) + 1
        elif cat == 'Ayudas':
            es_perm = it.pop('_es_permanente', '⏳ Plazo hasta' not in it.get('descripcion', ''))
            if re.search(r'\b(convocatoria abierta|todo el a[nñ]o|concesi[oó]n directa|hasta agotar (el )?(cr[eé]dito|presupuesto)|car[aá]cter permanente|plazo abierto permanente)\b', t_full, re.I):
                es_perm = True
            if re.search(r'\b(pr[oó]rroga|prorrogad[ao]s?|ampliaci[oó]n de(l)? plazo|se ampl[ií]a el plazo|ampliado el plazo)\b', t_full, re.I):
                it['prorroga'] = True
            es_campo = bool(re.search(r"agricult|agr[ií]col|agrari|ganad|avicult|ap[ií]col|viñed|vitivin|forestal|feader|pac\b|sigpac|silvopastor|razas aut[oó]ctonas|razas puras|frutas y hortalizas|lobo|oso pardo|caza|cineg[eé]tic", tit + ' ' + t_full[:500]))
            if es_campo:
                it['_descartar'] = True
                continue
            puntos = {k: len(rx.findall(tit))*3 + len(rx.findall(t_full)) for k, (u, rx) in bloques.items() if not (es_campo and k in ('familia','energia','becas','salud')) and (len(rx.findall(tit))*3 + len(rx.findall(t_full))) >= u}
            temas = [k for k, _ in sorted(puntos.items(), key=lambda x: x[1], reverse=True)[:2]]
            if es_perm:
                subs = ['todo_el_ano'] + [t for t in temas if t != 'todo_el_ano']
                it['permanente'] = True
            else:
                subs = temas or (['empleo'] if es_campo else ['todo_el_ano'])
            it['subcategorias'], it['subcategoria'] = subs, subs[0]
            for s in subs: res[f"Ayudas -> {s}"] = res.get(f"Ayudas -> {s}", 0) + 1
        f = str(it.get('fecha') or it.get('fecha_scraping') or '')[:10]
        if not re.match(r'^20\d{2}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$', f) or f > hoy_iso: f = hoy_iso
        it['fecha'] = f
        it.pop('_cuerpo_ok', None)
    items.sort(key=lambda x: str(x.get('fecha', '0000-00-00')), reverse=True)
    u_bono = "/".join(["https:/", "www.bonosocial.gob" + ".es", ""])
    if not any(u_bono in x.get('enlace', '') for x in items):
        items.append({"titulo": "Bono Social Eléctrico y Térmico (Descuento Factura Luz y Calefacción)", "descripcion": "Ayuda continua del Ministerio para consumidores vulnerables y familias numerosas.", "enlace": u_bono, "fuente": "Ministerio Transición Ecológica", "categoria": "Ayudas", "subcategoria": "todo_el_ano", "subcategorias": ["todo_el_ano", "energia"], "permanente": True, "fecha": hoy_iso})
        res["Ayudas -> energia"] = res.get("Ayudas -> energia", 0) + 1

    recursos_auditados = [
        {"titulo": "📋 Impresos Oficiales y Trámites SAC Miranda (Empadronamiento, IBI, Policía Local, Obras)", "descripcion": "Descarga oficial agrupada: Empadronamiento, Bonificación IBI Familia Numerosa, Pliego Descargo Policía Local, Obras/Vallas, Quema Huerta e Instancia General. Tel. SAC: 947 497 497.", "enlace": "https://mirandadeebro.es", "fuente": "Ayuntamiento de Miranda de Ebro", "categoria": "Miranda", "subcategoria": "info_local", "subcategorias": ["info_local"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "💳 Calendario Fiscal Recibos 2026–2027, Pago Tarjeta/Bizum y Volante Padrón", "descripcion": "Agua/Basuras 4T (1 ene–5 mar), Vados (1 mar–5 may), Vehículos (1 abr–5 jun), IBI (4 may–6 jul y 1 oct–7 dic). Tel. Recaudación: 947 34 91 12 · Hacienda Miranda (C/ Concepción Arenal, 46): 947 347 042.", "enlace": "https://mirandadeebro.es", "fuente": "Ayuntamiento de Miranda de Ebro", "categoria": "Miranda", "subcategoria": "info_local", "subcategorias": ["info_local"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🏭 Miranda Empresas, Vivero de Empresas y Suelo Industrial", "descripcion": "Oficina municipal de promoción económica, asesoramiento a emprendedores, vivero de empresas y suelo industrial en Miranda de Ebro.", "enlace": "https://mirandaempresas.com", "fuente": "Miranda Empresas", "categoria": "Miranda", "subcategoria": "ayudas", "subcategorias": ["ayudas"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🏥 Sacyl: Cita Previa Centro de Salud (Miranda Este / Oeste) y Vacunación", "descripcion": "Pide cita médica o de enfermería online en tu centro de salud de Miranda de Ebro y consulta campañas activas de vacunación.", "enlace": "https://saludcastillayleon.es", "fuente": "Sacyl — Junta de Castilla y León", "categoria": "Ayudas", "subcategoria": "familia", "subcategorias": ["familia", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "👵 Reconocimiento de Dependencia, Ayuda a Domicilio y Descanso del Cuidador", "descripcion": "Trámite continuo Junta CyL (IAPA 1454): valoración de grado, teleasistencia, ayuda a domicilio y prestación cuidador familiar. Tels: 983 415 194 / 983 412 251 / 012 y CEAS Miranda.", "enlace": "https://jcyl.es", "fuente": "Servicios Sociales CyL", "categoria": "Ayudas", "subcategoria": "familia", "subcategorias": ["familia", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🧓 Club de los 60, Envejecimiento Activo y Renta Garantizada de Ciudadanía", "descripcion": "Programas de viajes y actividades para mayores de 60 años y prestación económica periódica continua para familias vulnerables en Castilla y León.", "enlace": "https://jcyl.es", "fuente": "Servicios Sociales CyL", "categoria": "Ayudas", "subcategoria": "familia", "subcategorias": ["familia", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "💼 Oficina Electrónica de Empleo ECYL (Ofertas y Cursos Gratuitos)", "descripcion": "Consulta ofertas de empleo y formación en Miranda/Burgos (para inscribirte en ofertas del paro necesitas estar dado de alta como demandante ECYL y entrar con Cl@ve, certificado o usuario).", "enlace": "https://jcyl.es", "fuente": "ECYL — Junta de Castilla y León", "categoria": "Ayudas", "subcategoria": "empleo", "subcategorias": ["empleo", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🚗 DGT: Puntos del Carné, Multas, Cambio de Domicilio Vehículo y Cita Burgos", "descripcion": "Consulta tu saldo de puntos, paga o recurre multas, cambia el domicilio fiscal al empadronarte en Miranda o tramita transferencias.", "enlace": "https://www.dgt.gob.es", "fuente": "Dirección General de Tráfico", "categoria": "Miranda", "subcategoria": "info_local", "subcategorias": ["info_local"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🛡️ Seguridad Social (Importass): Vida Laboral, Jubilación y Complemento Infancia IMV", "descripcion": "Descarga tu vida laboral al instante, simula tu jubilación o consulta el Ingreso Mínimo Vital y complemento a la infancia.", "enlace": "https://www.seg-social.gob.es", "fuente": "Seguridad Social", "categoria": "Ayudas", "subcategoria": "todo_el_ano", "subcategorias": ["todo_el_ano", "mayores", "familia"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "🏠 Portal de Vivienda Castilla y León: Ayudas al Alquiler y Rehabilitación", "descripcion": "Consulta convocatorias vigentes y trámites continuos de ayuda al alquiler, acceso a vivienda y rehabilitación en Castilla y León.", "enlace": "https://vivienda.jcyl.es", "fuente": "Vivienda — Junta de Castilla y León", "categoria": "Ayudas", "subcategoria": "vivienda", "subcategorias": ["vivienda", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "⚡ Eficiencia Energética, Autoconsumo y Calderas (Junta de Castilla y León)", "descripcion": "Ayudas y deducciones vigentes para aislamiento térmico, energías renovables, autoconsumo y ahorro energético en hogares de CyL.", "enlace": "https://energia.jcyl.es", "fuente": "Energía — Junta de Castilla y León", "categoria": "Ayudas", "subcategoria": "energia", "subcategorias": ["energia", "todo_el_ano"], "permanente": True, "fecha": hoy_iso},
        {"titulo": "⚖️ Consumo Castilla y León: Reclamaciones, Arbitraje Gratuito y Bono Social", "descripcion": "Presenta consultas o solicitudes de arbitraje gratuito de consumo y revisa alertas de productos en Castilla y León.", "enlace": "https://jcyl.es", "fuente": "Consumo — Junta de Castilla y León", "categoria": "Ayudas", "subcategoria": "todo_el_ano", "subcategorias": ["todo_el_ano"], "permanente": True, "fecha": hoy_iso}
    ]
    for rf in recursos_auditados:
        if not any(rf['titulo'][:28] in x.get('titulo', '') for x in items):
            items.append(rf)

    proyectados = []
    rx_urg = re.compile(r"corte de agua|corte de tr[aá]fico|calle cortada|emergencia|alerta|aviso urgente|desv[ií]o|inundaci|nevada|hielo", re.I)
    for it in list(items):
        cat_i = it.get('categoria', '')
        sub_i = it.get('subcategoria', '')
        tf = (it.get('titulo', '') + ' ' + it.get('descripcion', '')).lower()
        if cat_i == 'Miranda' and sub_i == 'ayudas':
            cp_ay = dict(it)
            cp_ay['categoria'] = 'Ayudas'
            es_c = bool(re.search(r"agricult|agr[ií]col|ganad", tf))
            pts = {k: len(rx.findall(tf)) for k, (u, rx) in bloques.items() if not (es_c and k in ('familia','energia','becas')) and len(rx.findall(tf)) >= 1}
            tms = [k for k, _ in sorted(pts.items(), key=lambda x: x[1], reverse=True)[:2]] or ['todo_el_ano']
            cp_ay['subcategorias'], cp_ay['subcategoria'] = tms, tms[0]
            proyectados.append(cp_ay)
        if cat_i == 'Ayudas' and re.search(r"miranda de ebro|comarca del ebro", tf):
            cp_mi = dict(it)
            cp_mi['categoria'] = 'Miranda'
            sub_m = 'empleo' if ('empleo' in (it.get('subcategorias') or []) or re.search(r'empleo ayto|oposici[oó]n|plazas? vacantes?|bolsa de empleo|plan de empleo', tf)) else 'ayudas'
            cp_mi['subcategoria'], cp_mi['subcategorias'] = sub_m, [sub_m]
            proyectados.append(cp_mi)
        if cat_i == 'Miranda' and rx_urg.search(tf):
            cp_al = dict(it)
            cp_al['categoria'] = 'Alertas'
            proyectados.append(cp_al)
        if cat_i == 'Alertas' and re.search(r"miranda de ebro|ap-1|n-1\b", tf):
            cp_ma = dict(it)
            cp_ma['categoria'] = 'Miranda'
            cp_ma['subcategoria'], cp_ma['subcategorias'] = 'info_local', ['info_local']
            proyectados.append(cp_ma)
        if (cat_i == 'Ayudas' and 'becas' in (it.get('subcategorias') or [])) or (cat_i == 'Miranda' and re.search(r"beca|escolar|colegio|instituto|estudiante|educaci[oó]n", tf)):
            tf = (it.get('titulo', '') + ' ' + it.get('descripcion', '')).lower()
            if re.search(r"formaci[oó]n profesional|\bfp\b|grado medio|grado superior", tf):
                dests = ["cifp_rioebro", "itm_miranda"]
            elif "idioma" in tf or "eoi" in tf:
                dests = ["eoi_miranda"]
            elif "conservatorio" in tf or "música" in tf:
                dests = ["cons_miranda"]
            elif "adulto" in tf:
                dests = ["cepa_aquende"]
            elif re.search(r"escuela infantil|0-3 a[nñ]os|guarder[ií]a", tf):
                dests = ["eei_altamira", "ei_colorines", "ei_otto"]
            elif re.search(r"secundaria|\beso\b|bachillerato|instituto", tf):
                dests = ["ies_urbina", "ies_obarenes", "col_sscc"]
            elif re.search(r"infantil|primaria|colegio|escolar|libros de texto|comedor escolar", tf):
                dests = ["ceip_anduva", "ceip_cervantes", "ceip_lacharca", "ceip_matillas", "ceip_angeles", "ceip_principe", "ceip_altamira", "col_safam", "col_sscc"]
            else:
                dests = []
            for cid_d in dests:
                cp = dict(it)
                cp['categoria'] = 'Mi Ciudad'
                cp['subcategoria'] = 'educacion'
                cp['subcategorias'] = ['educacion']
                cp['centro_id'] = cid_d
                cp['orden_edu'] = 47
                proyectados.append(cp)
    if proyectados:
        items.extend(proyectados)
        print(f"🔀 Proyección transversal: {len(proyectados)} copias educativas enviadas a centros de Miranda.")
    items[:] = [x for x in items if not x.pop("_descartar", False)]
    print(f"🧭 Desglose v144: {res}")


def obtener_educacion_miranda(items_previos):
    hoy = datetime.now()
    ini = hoy.year if hoy.month >= 9 else hoy.year - 1
    viejos = tuple(str(y) for y in range(2005, ini))
    base_j = ".centros.educa." + "jcyl.es/sitio/"
    centros = [
        ("ceip_anduva", "CEIP Anduva", "https://ceipanduva" + base_j),
        ("ceip_lacharca", "CEIP La Charca", "https://ceiplacharca" + base_j),
        ("ceip_matillas", "CEIP Las Matillas", "https://ceiplasmatillas" + base_j),
        ("ceip_principe", "CEIP Príncipe de España", "https://ceipprincipedeespana" + base_j),
        ("ies_urbina", "IES Fray Pedro de Urbina", "https://iesfraypedrodeurbina" + base_j),
        ("ies_obarenes", "IES Montes Obarenes", "https://iesmontesobarenes" + base_j),
        ("eoi_miranda", "EOI Miranda", "https://eoimirandadeebro" + base_j),
    ]
    blanca = ("admisi", "matr", "escolariza", "puertas abiertas", "baremo", "beca", "ayuda", "libro", "releo", "comedor", "madrug", "transport", "calendario", "horario", "atención a familias", "atención a padres", "tutor", "stilus", "justificante", "título", "titulo", "formación profesional", "bachillerato a distancia", "itinerario", "ausencias del profesorado")
    negra = ("programaci", "propuesta", "erasmus", "biling", "consejo escolar", "elecci", "anulaci", "renuncia", "biblioteca", "mercadillo", "certamen", "convalidaci", "tasa", "that´s english en las redes", "página oficial e información", "formación del profesorado", "competencia digital", "escuelas amigas")
    nuevos = []
    for cid, cnom, url in centros:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            html = urllib.request.urlopen(req, timeout=8).read(2 * 1024 * 1024).decode("iso-8859-1", errors="replace")
            vistos = set()
            for href, txt in re.findall(r'<a[^>]+href="([^"]*wid_item=[^"]+)"[^>]*>(.*?)</a>', html, flags=re.S):
                t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", txt)).strip()
                tl = t.lower()
                ruta = href.split("sitio/")[-1].replace("&amp;", "&")
                if not t or ruta in vistos or len(t) < 5: continue
                if any(n in tl for n in negra) or not any(b in tl for b in blanca): continue
                if any(v in tl for v in viejos) and str(ini) not in tl and str(ini + 1) not in tl: continue
                vistos.add(ruta)
                prio = 50 if any(k in tl for k in ("admisi", "matr", "escolariza", "puertas")) else (40 if any(k in tl for k in ("beca", "ayuda", "libro", "releo")) else (30 if any(k in tl for k in ("comedor", "madrug", "transport")) else 20))
                nuevos.append({
                    "titulo": f"{t} ({cnom})",
                    "descripcion": f"Información oficial de {cnom} · Curso {ini}/{ini+1}.",
                    "enlace": url + ruta,
                    "fuente": cnom,
                    "categoria": "Mi Ciudad",
                    "subcategoria": "educacion",
                    "centro_id": cid,
                    "orden_edu": prio,
                    "fecha": hoy.strftime("%Y-%m-%d")
                })
        except Exception:
            heredados = [x for x in (items_previos or []) if x.get("centro_id") == cid]
            nuevos.extend(heredados)
    # Web #1 (CEIP Cervantes) y Web #2 (CEIP Los Ángeles) — criba verificada + anti-plazo-cerrado + dedup transversal
    enlaces_globales = {x.get("enlace") for x in (items_previos or []) if x.get("enlace") and not x.get("centro_id")}
    u_cerv = "/".join(["https:/", "ceip-cervantes.centros.educa" + ".jcyl.es", "sitio", ""])
    u_ang = "/".join(["https:/", "ceiplosangeles.centros.educa" + ".jcyl.es", "sitio", ""])
    fichas_w12 = [
        ("ceip_cervantes", "CEIP Cervantes", f"Libros de Texto {ini}/{ini+1} (CEIP Cervantes)", "Listado oficial de libros de texto vigentes. Cambios de optativas por correo en junio.", u_cerv + "upload/LIBROS_DE_TEXTO.pdf", 46),
        ("ceip_cervantes", "CEIP Cervantes", "Comedor Escolar: Normas y Solicitud de Plaza (CEIP Cervantes)", "Modalidad habitual y esporádica (<50%). Baja con 2 días de antelación en el centro.", u_cerv + "upload/SOLICITUD_PLAZA_COMEDOR.pdf", 35),
        ("ceip_cervantes", "CEIP Cervantes", "Madrugadores: Cuota 16 €/mes y Solicitud (CEIP Cervantes)", "Enviar impreso a 09003861@educa.jcyl.es y madrugadorescervantes@gmail.com.", u_cerv + "upload/SOLICITUD_PLAZA_MADRUGADORES.pdf", 34),
        ("ceip_angeles", "CEIP Los Ángeles", f"Libros de Texto {ini}/{ini+1} (CEIP Los Ángeles)", "Listado oficial de libros de texto del curso vigente en el CEIP Comarcal Los Ángeles.", u_ang + "upload/LIBROS_2026-2027_1.pdf", 46),
        ("ceip_angeles", "CEIP Los Ángeles", f"Material Escolar {ini}/{ini+1} (CEIP Los Ángeles)", "Listado oficial de material escolar por curso en el CEIP Comarcal Los Ángeles.", u_ang + "upload/Listado_de_materiales_2026-2027_.pdf", 45),
        ("ceip_angeles", "CEIP Los Ángeles", f"Calendario Escolar {ini}/{ini+1} (CEIP Los Ángeles)", "Calendario escolar propio y días no lectivos del CEIP Comarcal Los Ángeles.", u_ang + "upload/calendario_26-27.pdf", 30),
        ("ceip_angeles", "CEIP Los Ángeles", "Transporte Escolar Gratuito Rural (CEIP Los Ángeles)", "Autobuses Herrera S.A. desde pedanías. Salidas 15:00 (jun/sep) y 16:00 (oct-may).", u_ang + "index.cgi?wid_seccion=7&wid_item=63", 36),
        ("ceip_angeles", "CEIP Los Ángeles", "Madrugadores: Horario 08:30 y Cuotas 16 €/mes o 3 €/día (CEIP Los Ángeles)", "Entrada flexible 08:30–09:30. Justificante de ingreso a madrugadores.burgos@cidi.com.", u_ang + "index.cgi?wid_seccion=7&wid_item=440", 35),
        ("ceip_angeles", "CEIP Los Ángeles", f"Impresos Comedor y Madrugadores {ini}/{ini+1} (CEIP Los Ángeles)", "Descarga oficial de solicitudes de plaza, esporádicos, bonificaciones y bajas.", u_ang + "index.cgi?wid_seccion=43&wid_item=414", 34),
    ]
    for cid_w, nom_w, tit_w, desc_w, url_w, pr_w in fichas_w12:
        if url_w in enlaces_globales:
            continue
        if "index.cgi?" in url_w:
            try:
                hw = urllib.request.urlopen(urllib.request.Request(url_w, headers={"User-Agent": "Mozilla/5.0"}), timeout=6).read(400000).decode("utf-8", errors="replace").lower()
                if any(k in hw for k in ("plazo cerrado", "plazo finalizado", "no abierto plazo")):
                    continue
            except Exception:
                pass
        nuevos.append({"titulo": tit_w, "descripcion": desc_w, "enlace": url_w, "fuente": nom_w, "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": cid_w, "orden_edu": pr_w, "fecha": hoy.strftime("%Y-%m-%d")})

    # Web #3 (CEIP Virgen de Altamira) — criba verificada por mensaje completo
    u_alt = "/".join(["https:/", "ceipaltamira.centros.educa" + ".jcyl.es", "sitio", ""])
    fichas_w3 = [
        ("ceip_altamira", "CEIP Virgen de Altamira", f"Libros de Texto {ini}/{ini+1} Infantil y Primaria (CEIP Altamira)", "Listado oficial por etapas publicado en la web del CEIP Virgen de Altamira.", u_alt + "index.cgi?wid_seccion=20&wid_item=81", 46),
        ("ceip_altamira", "CEIP Virgen de Altamira", f"Material Escolar {ini}/{ini+1} por cursos (CEIP Altamira)", "Relación oficial de material escolar vigente en el CEIP Virgen de Altamira.", u_alt + "index.cgi?wid_seccion=20&wid_item=88", 45),
        ("ceip_altamira", "CEIP Virgen de Altamira", "Madrugadores: Entrada flexible 07:45 a 09:00 (CEIP Altamira)", "Lunes a viernes de septiembre a junio. Solicitud presencial en Dirección.", u_alt + "index.cgi?wid_seccion=16&wid_item=73", 35),
        ("ceip_altamira", "CEIP Virgen de Altamira", f"Actividades Extraescolares {ini}/{ini+1} · 16:00 a 17:00 (CEIP Altamira)", "De lunes a jueves (promovidas por el centro y la AMPA). Inscripción vía enlace/QR.", u_alt + "index.cgi?wid_seccion=24&wid_item=92", 34),
        ("ceip_altamira", "CEIP Virgen de Altamira", f"Calendario Escolar {ini}/{ini+1} (CEIP Altamira)", "Calendario lectivo oficial del curso vigente en el CEIP Virgen de Altamira.", u_alt + "index.cgi?wid_seccion=3&wid_item=20", 30),
    ]
    for cid_w, nom_w, tit_w, desc_w, url_w, pr_w in fichas_w3:
        if url_w not in enlaces_globales:
            nuevos.append({"titulo": tit_w, "descripcion": desc_w, "enlace": url_w, "fuente": nom_w, "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": cid_w, "orden_edu": pr_w, "fecha": hoy.strftime("%Y-%m-%d")})

    # Web #4 (CEPA Real Aquende) — criba verificada por mensaje completo
    u_aq = "/".join(["https:/", "ceparealaquende.centros.educa" + ".jcyl.es", "sitio", ""])
    fichas_w4 = [
        ("cepa_aquende", "CEPA Real Aquende", f"Oferta Formativa {ini}/{ini+1} Adultos (CEPA Real Aquende)", "ESPA (Secundaria), Español para extranjeros, Inglés, Informática, Fontanería y Pruebas Libres.", u_aq + "index.cgi?wid_seccion=26&wid_item=73", 48),
        ("cepa_aquende", "CEPA Real Aquende", f"Información y Plazos de Matrícula Miranda {ini}/{ini+1} (CEPA Real Aquende)", "Plazos ordinario/extraordinario y requisitos de admisión en Miranda de Ebro.", u_aq + "index.cgi?wid_seccion=26&wid_item=72", 47),
        ("cepa_aquende", "CEPA Real Aquende", f"Impreso Matrícula Secundaria Adultos ESPA {ini}/{ini+1} (CEPA Real Aquende)", "Formulario oficial PDF de matrícula para Educación Secundaria de Personas Adultas.", u_aq + "upload/Solicitud_matricula_ESPA_2026-27.pdf", 46),
        ("cepa_aquende", "CEPA Real Aquende", f"Impreso Matrícula Talleres (Inglés, Informática, Fontanería) {ini}/{ini+1}", "Formulario oficial PDF de inscripción en talleres formativos del CEPA Real Aquende.", u_aq + "upload/Solicitud_matricula_TALLERES_2026-27.pdf", 45),
        ("cepa_aquende", "CEPA Real Aquende", "Aula Mentor: Cursos Online Oficiales y Matrícula (CEPA Real Aquende)", "Formación abierta a distancia con certificación oficial e impreso de inscripción.", u_aq + "index.cgi?wid_seccion=4&wid_item=100", 40),
        ("cepa_aquende", "CEPA Real Aquende", f"Libros de Texto Secundaria ESPA {ini}/{ini+1} (CEPA Real Aquende)", "Relación oficial de libros e ISBN para 1º a 4º de ESPA en Miranda de Ebro.", u_aq + "index.cgi?wid_seccion=20&wid_item=79", 32),
        ("cepa_aquende", "CEPA Real Aquende", f"Libros Talleres de Inglés {ini}/{ini+1} (CEPA Real Aquende)", "Manuales oficiales por niveles para los talleres de inglés de adultos.", u_aq + "index.cgi?wid_seccion=20&wid_item=80", 31),
    ]
    for cid_w, nom_w, tit_w, desc_w, url_w, pr_w in fichas_w4:
        if url_w not in enlaces_globales:
            nuevos.append({"titulo": tit_w, "descripcion": desc_w, "enlace": url_w, "fuente": nom_w, "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": cid_w, "orden_edu": pr_w, "fecha": hoy.strftime("%Y-%m-%d")})

    # Web #5 (CIFP Río Ebro) — criba verificada por mensaje completo
    u_rio = "/".join(["https:/", "cifprioebro.centros.educa" + ".jcyl.es", "sitio", ""])
    fichas_w5 = [
        ("cifp_rioebro", "CIFP Río Ebro", f"Admisión y Matrícula FP {ini}/{ini+1} · Vacantes (CIFP Río Ebro)", "Calendario oficial de admisión, fase de resultas, matrícula y vacantes en Miranda.", u_rio + "index.cgi?wid_seccion=13&wid_item=250", 48),
        ("cifp_rioebro", "CIFP Río Ebro", "FP Grado Básico: Peluquería, Electricidad e Informática (CIFP Río Ebro)", "Especialidades y requisitos de acceso a Formación Profesional Básica en Miranda.", u_rio + "index.cgi?wid_seccion=8&wid_item=57", 45),
        ("cifp_rioebro", "CIFP Río Ebro", "FP Grado Medio: Sanidad, Vehículos, Ferroviario, Electricidad e Informática", "Ciclos formativos de Técnico en el CIFP Río Ebro de Miranda de Ebro.", u_rio + "index.cgi?wid_seccion=8&wid_item=56", 44),
        ("cifp_rioebro", "CIFP Río Ebro", "FP Grado Superior: Laboratorio Clínico, Anatomía, Robótica y Estética", "Ciclos formativos de Técnico Superior en el CIFP Río Ebro de Miranda.", u_rio + "index.cgi?wid_seccion=8&wid_item=55", 43),
        ("cifp_rioebro", "CIFP Río Ebro", "Impresos Secretaría FP: Títulos, Convalidaciones y Exención FCT", "14 formularios oficiales descargables (Títulos Técnico/Superior, módulos y FCT).", u_rio + "index.cgi?wid_seccion=13&wid_item=272", 40),
        ("cifp_rioebro", "CIFP Río Ebro", "Bolsa de Empleo FP Alumnos y Empresas (bolsaempleo@rioebrofp.es)", "Intermediación laboral FPempresa (Sanidad, Industria, Informática, Vehículos). Tel: 947 102 821.", u_rio + "index.cgi?wid_seccion=25", 39),
    ]
    for cid_w, nom_w, tit_w, desc_w, url_w, pr_w in fichas_w5:
        if url_w not in enlaces_globales:
            nuevos.append({"titulo": tit_w, "descripcion": desc_w, "enlace": url_w, "fuente": nom_w, "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": cid_w, "orden_edu": pr_w, "fecha": hoy.strftime("%Y-%m-%d")})

    u_eei = "/".join(["https:/", "eeinuestrasenoradealtamira.centros.educa" + ".jcyl.es", "sitio", ""])
    u_sf = "/".join(["https:/", "safamiranda.blogspot" + ".com", ""])
    u_sc = "/".join(["https:/", "www.ssccmiranda" + ".com", ""])
    u_ay = "/".join(["https:/", "www.mirandadeebro" + ".es", ""])
    fichas_w69 = [
        ("eei_altamira", "EEI Nuestra Señora de Altamira", "Portal Oficial EEI Nuestra Señora de Altamira (0–3 años)", "Escuela Pública Infantil (Camino de Anduva, s/n · Tel: 947 31 03 73). Horario 07:30–17:00.", u_eei, 45),
        ("col_safam", "Colegio Sagrada Familia", f"Libros de Texto {ini}/{ini+1} y Guía Compra Educamos (Sagrada Familia)", "Compra por lotes en Educamos (pago antes del 3 sept). Dudas: libros@sfm.fundacioneducere.es.", u_sf + "p/libros-de-texto.html", 46),
        ("col_safam", "Colegio Sagrada Familia", "Impreso Alta/Renovación Educamos y Comedor (Sagrada Familia)", "Trámite continuo: descargar solicitud y remitir escaneada a 09004026@educa.jcyl.es.", u_sf + "p/impreso-educamos.html", 42),
        ("col_safam", "Colegio Sagrada Familia", "Comedor Escolar y Programa Activa-Madrugadores (Sagrada Familia)", "Madrugadores 07:45–09:30, Comedor (Gastronomía Cantábrica) 12:30–15:00 y Extraescolares AMPA.", u_sf + "p/servicios.html", 38),
        ("col_safam", "Colegio Sagrada Familia", f"Calendario Escolar {ini}/{ini+1} y Horarios (Sagrada Familia)", "Inicio Infantil/Primaria 9 sept, ESO 15 sept, festivos locales Miranda y fin de curso 24 jun.", u_sf + "p/calendario-escolar-2026-2027.html", 33),
        ("col_sscc", "Colegio Sagrados Corazones", "Oferta Educativa, Carta de Servicios y Libros de Texto (SS.CC.)", "Etapas (Infantil, EPO, ESO, Bachillerato Dual), Carta de Servicios y libros por curso.", u_sc + "oferta-educativa-del-curso-actual/", 45),
        ("col_sscc", "Colegio Sagrados Corazones", "Admisiones y Solicitud de Entrevista Familias (Sagrados Corazones)", "Presentación de proyectos educativos por etapa y solicitud de entrevista en C/ San Francisco, 15.", u_sc + "admisiones/", 44),
        ("col_sscc", "Colegio Sagrados Corazones", "Comedor Escolar con Cocina Propia (Colegio Sagrados Corazones)", "Todos los niveles de septiembre a junio, cuidadoras en Infantil y opción continuada o días sueltos.", u_sc + "comedor/", 38),
        ("col_sscc", "Colegio Sagrados Corazones", "Transporte Escolar Urbano Infantil y Primaria (Sagrados Corazones)", "Modalidad ordinaria de 4 viajes diarios (entradas y salidas) o modalidad de 2 servicios.", u_sc + "transporte-escolar/", 37),
        ("col_sscc", "Colegio Sagrados Corazones", "Programa Madrugadores 07:45–09:15 y 08:45–09:15 (Sagrados Corazones)", "Servicio continuo de septiembre a junio con dos franjas horarias y dinamización lúdica.", u_sc + "madrugadores/", 36),
        ("cons_miranda", "Conservatorio Dionisio Díez", "Conservatorio Profesional de Música Dionisio Díez (Información y Tasas)", "C/ Entrehuertas, 10 · L–V 15:00–22:00 · Tel: 947 33 58 44 / 670 50 62 06 · secretaria.conservatorio@mirandadeebro.es.", u_ay, 42),
    ]
    for cid_w, nom_w, tit_w, desc_w, url_w, pr_w in fichas_w69:
        if url_w not in enlaces_globales or cid_w == "cons_miranda":
            nuevos.append({"titulo": tit_w, "descripcion": desc_w, "enlace": url_w, "fuente": nom_w, "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": cid_w, "permanente": True, "orden_edu": pr_w, "fecha": hoy.strftime("%Y-%m-%d")})

    from email.utils import parsedate_to_datetime
    b_itm = "https://www.itimiranda" + ".com"
    fijos_itm = [
        ("Secretaría Virtual ITM (Certificados, Convalidaciones, Títulos y Trámites)", "/secretaria-virtual-del-itm/", 45),
        ("Bolsa de Empleo Alumnos ITM (Ofertas activas en Miranda)", "/itm-quienes-somos/bolsa-empleo-alumnos/", 44),
        ("Agencia de Colocación ITM (Intermediación laboral gratuita)", "/agencia-de-colocacion/", 43),
        ("Cursos gratuitos para Desempleados y Trabajadores (ITM)", "/formacion-para-desempleados/", 42),
        ("Formación para Trabajadores en activo (ITM)", "/formacion-para-trabajadores/", 41),
        ("Catálogo de Cursos Online y Presenciales (Excel, Word, Carretilla, Grúa...)", "/cursos/", 40),
        ("Curso Básico de Protección Radiológica (CSN — Online y Presencial)", "/formacion-continua/curso-basico-de-proteccion-radiologica/", 39),
        ("FP Dual (Formación compartida centro y empresa — ITM)", "/que-es-formacion-profesional/fp-dual/", 38),
        ("FP Comercio, Marketing y Administración (Grado Medio y Superior)", "/que-es-formacion-profesional/comercio-marketing-y-administracion/", 37),
        ("FP Fabricación Mecánica (Mecanizado, Diseño y Programación)", "/que-es-formacion-profesional/fabricacion-mecanica/", 36),
        ("FP Instalación y Mantenimiento (Electromecánica y Mecatrónica)", "/que-es-formacion-profesional/instalacion-y-mantenimiento/", 35),
        ("FP Hostelería y Turismo (Cocina, Gastronomía y Dirección)", "/que-es-formacion-profesional/hosteleria-y-turismo/", 34),
        ("Servicio de Orientación Académica y Profesional (Alumnado y Familias)", "/servicio-de-orientacion/", 33),
        ("Prácticas en Empresa (FFE) y Régimen Intensivo (ITM)", "/ofertas-ffe/", 32),
        ("Trabaja con nosotros (Envío de CV al ITM Miranda)", "/itm-quienes-somos/trabaja-con-nosotros/", 31),
        ("Quejas y Sugerencias (Atención al usuario — ITM)", "/itm-quienes-somos/quejas/", 30),
        ("Servicio de Catering (ITM Miranda)", "/otros-servicios/servicio-de-catering/", 29),
        ("Servicio de Restaurante (ITM Miranda)", "/otros-servicios/servicio-de-restaurante/", 28),
        ("Otros Servicios y Alquiler de Espacios para Reuniones/Charlas (ITM)", "/otros-servicios/", 27),
    ]
    for tit_i, ruta_i, pr_i in fijos_itm:
        nuevos.append({"titulo": tit_i, "descripcion": "Recurso oficial permanente del ITM — Instituto Técnico Industrial de Miranda.", "enlace": b_itm + ruta_i, "fuente": "ITM Miranda", "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": "itm_miranda", "permanente": True, "orden_edu": pr_i, "fecha": hoy.strftime("%Y-%m-%d")})
    try:
        rss_itm = urllib.request.urlopen(urllib.request.Request(b_itm + "/feed/", headers={"User-Agent": "Mozilla/5.0"}), timeout=8).read(2 * 1024 * 1024).decode("utf-8", errors="replace")
        for it in re.findall(r"<item>(.*?)</item>", rss_itm, flags=re.S)[:8]:
            tm = re.search(r"<title>(.*?)</title>", it, flags=re.S)
            lm = re.search(r"<link>(.*?)</link>", it, flags=re.S)
            pm = re.search(r"<pubDate>(.*?)</pubDate>", it, flags=re.S)
            t = re.sub(r"<!\[CDATA\[|\]\]>", "", tm.group(1)).strip() if tm else ""
            l = lm.group(1).strip() if lm else (b_itm + "/")
            dt_pub = parsedate_to_datetime(pm.group(1).strip()).replace(tzinfo=None) if pm else hoy
            if t and (hoy - dt_pub).days <= 45 and not any(str(y) in t for y in range(2005, ini)):
                nuevos.append({"titulo": f"{t} (ITM Miranda)", "descripcion": f"Convocatoria oficial vigente ITM Miranda · Curso {ini}/{ini+1}.", "enlace": l, "fuente": "ITM Miranda", "categoria": "Mi Ciudad", "subcategoria": "educacion", "centro_id": "itm_miranda", "orden_edu": 50, "fecha": dt_pub.strftime("%Y-%m-%d")})
    except Exception:
        nuevos.extend([x for x in (items_previos or []) if x.get("centro_id") == "itm_miranda" and not x.get("permanente")])
    b_ed = "/".join(["https:/", "www.educa" + ".jcyl.es"])
    vistos_ed = {x.get("enlace") for x in (items_previos or []) if x.get("enlace")}
    docentes = ("interin", "oposicion", "traslado", "inspector", "carrera profesional", "profesorado", "maestros", "catedrático", "aisi", "religión", "especial dificultad", "tribunal", "comisión de selección")
    for cid_rss in ("5", "2820", "8724"):
        try:
            u_rss = f"{b_ed}/educacyl/cm/rss?locale=es_ES&textOnly=false&rssContent={cid_rss}"
            xml_ed = urllib.request.urlopen(urllib.request.Request(u_rss, headers={"User-Agent": "Mozilla/5.0"}), timeout=8).read(2 * 1024 * 1024).decode("utf-8", errors="replace")
            for it in re.findall(r"<item>(.*?)</item>", xml_ed, flags=re.S):
                tm = re.search(r"<title>(.*?)</title>", it, flags=re.S)
                lm = re.search(r"<link>(.*?)</link>", it, flags=re.S)
                pm = re.search(r"<pubDate>(.*?)</pubDate>", it, flags=re.S)
                t = _html.unescape(_html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", tm.group(1)))).strip() if tm else ""
                l = _html.unescape(lm.group(1).strip()) if lm else ""
                if not t or not l or l in vistos_ed or any(d in t.lower() for d in docentes): continue
                dt_p = parsedate_to_datetime(pm.group(1).strip()).replace(tzinfo=None) if pm else hoy
                if (hoy.date() - dt_p.date()).days > 45: continue
                vistos_ed.add(l)
                nuevos.insert(0, {"titulo": t, "descripcion": "Convocatoria o resolución educativa oficial de la Junta de Castilla y León.", "enlace": l, "fuente": "Educacyl · Junta CyL", "categoria": "Ayudas", "subcategoria": "energia", "fecha": dt_p.strftime("%Y-%m-%d")})
        except Exception:
            pass
    return nuevos

def obtener_tiempo_miranda():
    try:
        u = "https://api.open-meteo" + ".com/v1/forecast?latitude=42.6865&longitude=-2.9469&current=temperature_2m,weather_code&timezone=Europe%2FMadrid&forecast_days=1"
        raw = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=8).read().decode('utf-8')
        d = json.loads(raw)
        return {"code": int(d["current"]["weather_code"]), "temp": round(d["current"]["temperature_2m"])}
    except Exception:
        return {"code": 2, "temp": None}

if __name__ == '__main__':
    print(f"🔄 Actualizando datos... ({datetime.now().strftime('%Y-%m-%d %H:%M')})")
    auto_sanar_contenido()
    data = obtener_datos()
    data['contenido'].extend(obtener_documentacion_oculta_miranda(data['contenido']))
    data['contenido'].extend(obtener_educacion_miranda(data['contenido']))
    clasificar_y_etiquetar_todo(data['contenido'])
    data['farmacia_guardia'] = obtener_farmacia_miranda()
    data['tiempo_miranda'] = obtener_tiempo_miranda()
    auditar_enlaces_y_guardar_salud(data['contenido'], data['ultima_actualizacion'])
    guardar_datos(data)
    total = len(data['contenido'])
    print(f"✅ Contenido actualizado: {total} elementos guardados.")
    cats = {}
    for item in data['contenido']:
        c = item['categoria']
        cats[c] = cats.get(c, 0) + 1
    print("📊 Por categoría:", cats)
    print("🔗 Enlaces únicos:", len(set(i['enlace'] for i in data['contenido'] if i.get('enlace'))))
    st = json.load(open("estado_robot.json", encoding="utf-8")) if os.path.exists("estado_robot.json") else {}
    caidos_txt = "\n".join([f"- {c['titulo']} -> {c['error']}" for c in st.get("enlaces_caidos", [])]) or "Ninguno (0 caídos)"
    inf = (
        f"INFORME MIRANDA AL DIA | SW v161 | Miranda='Mi Ciudad' | Botones: 2x3 (6 Ayudas, 6 Miranda) | Revision: {st.get('ultima_revision','?')} | Items: {total}\n"
        f"Repo: gaztelugatxe10/escudo-ciudadano | Despertador: cron-job.org -> workflow_dispatch (actualizar.yml)\n"
        f"Fallos seguidos: {st.get('fallos_seguidos',0)} | Enlaces caidos:\n{caidos_txt}\n"
    )
    open("INFORME_FALLO_IA.txt", "w", encoding="utf-8").write(inf)