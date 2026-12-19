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
        'categoria': 'Mi Ciudad',
        'ambito': 'Miranda de Ebro',
        'tiene_fecha': True
    }
]

AÑO_ACTUAL = datetime.now().year
AÑOS_ACEPTADOS = {str(AÑO_ACTUAL), str(AÑO_ACTUAL + 1)}  # 2026, 2027
MAX_POR_CATEGORIA = 12
DIAS_MAX_ANTIGUEDAD = 30

# Guías atemporales fijas (SIEMPRE incluidas)
GUIAS_FIJAS = [
    {"tipo": "guia", "categoria": "Guías", "titulo": "INCIBE: Teléfono 017 (Ciberseguridad)", "descripcion": "Línea gratuita de ayuda en ciberseguridad para ciudadanos y empresas.", "accion": "Ver en fuente oficial ↗", "enlace": "https://www.incibe.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Robo de tarjeta bancaria", "descripcion": "Pasos inmediatos: Bloquear en app, llamar al banco, revisar movimientos, denunciar.", "accion": "Ver en fuente oficial ↗", "enlace": "https://clientebancario.bde.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Tráfico DGT: Multas y estado carreteras", "descripcion": "Consulta multas pendientes y estado del tráfico en tiempo real.", "accion": "Ver en fuente oficial ↗", "enlace": "https://sede.dgt.gob.es", "ambito": "Nacional"},
    {"tipo": "guia", "categoria": "Guías", "titulo": "Farmacias de guardia (Burgos)", "descripcion": "Localiza la farmacia de guardia más cercana en tu zona.", "accion": "Ver en fuente oficial ↗", "enlace": "https://www.cofbu.es/farmacias-guardia/", "ambito": "Burgos"}
]

# Ayuda fija: Bono Social Eléctrico + convocatorias 2026/2027 CyL
AYUDAS_FIJAS = [
    {
        "tipo": "ayuda",
        "categoria": "Ayudas",
        "titulo": "Bono Social Eléctrico - Descuento en factura de la luz para consumidores vulnerables",
        "descripcion": "Ayuda fija: Descuento del 25%-100% en factura eléctrica para consumidores vulnerables, severamente vulnerables y en riesgo de exclusión. Renovado automáticamente cada 2 años.",
        "accion": "Ver en fuente oficial ↗",
        "enlace": "https://www.bonosocial.gob.es",
        "ambito": "Nacional"
    },
    {
        "tipo": "ayuda",
        "categoria": "Ayudas",
        "titulo": "Convocatorias de Ayudas y Subvenciones Castilla y León 2026-2027",
        "descripcion": "Portal oficial de convocatorias vigentes de la Junta de Castilla y León para los ejercicios 2026 y 2027. Incluye ayudas agrarias, medioambientales, empleo, industria, cultura y servicios sociales.",
        "accion": "Ver en fuente oficial ↗",
        "enlace": "https://www.tramitacastillayleon.jcyl.es/web/jcyl/AdministracionElectronica/es/Plantilla100/1284165764227/_/",
        "ambito": "Castilla y León"
    }
]

def es_anio_aceptado(titulo):
    """Para feeds sin fecha: acepta solo si menciona año actual o siguiente"""
    return any(año in titulo for año in AÑOS_ACEPTADOS)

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
            
            if fecha_item and fecha_item >= limite_fecha:
                items_validos.append(item)
            elif not fecha_item and cat in ['Alertas', 'Ayudas', 'Mi Ciudad']:
                # Si no tiene fecha parseable pero es categoría dinámica, ser conservador
                items_validos.append(item)
                
    except FileNotFoundError:
        pass
    except Exception as e:
        print(f"⚠️ Error leyendo contenido existente: {e}")
    
    return items_validos, enlaces_vistos


def obtener_alertas_aemet():
    """Obtiene avisos meteorológicos activos de AEMET para Burgos y entorno."""
    alertas = []
    vistas = set()
    url = "https://www.aemet.es" + "/documentos_d/eltiempo/prediccion/avisos/rss/CAP_AFAE_wah_RSS.xml"
    zonas_clave = ['BURGOS', 'TREVIÑO']
    try:
        headers = {'User-Agent': 'Mozilla/5.0 (EscudoCiudadano/1.0)', 'Accept-Encoding': 'gzip'}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as r:
            raw = r.read()
            if r.info().get('Content-Encoding') == 'gzip':
                raw = gzip.decompress(raw)
            root = ET.fromstring(raw.decode('utf-8', errors='ignore'))
            hoy_str = datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d')
            for it in root.findall('.//item'):
                titulo = html.unescape(it.findtext('title', '').strip())
                if not any(z in titulo.upper() for z in zonas_clave):
                    continue
                if titulo in vistas:
                    continue
                vistas.add(titulo)
                desc_raw = it.findtext('description', '')
                desc_limpia = re.sub('<[^<]+?>', ' ', html.unescape(desc_raw))
                desc_limpia = re.sub(r'\s+', ' ', desc_limpia).strip()
                if len(desc_limpia) > 190:
                    desc_limpia = desc_limpia[:187] + '...'
                t_up = titulo.upper()
                cod_zona = '670905' if 'IBÉRICA' in t_up else ('670902' if 'NORTE' in t_up else ('670901' if 'CANTÁBRICA' in t_up else ('670904' if 'MESETA' in t_up else '')))
                enlace = ('https://www.' + 'aemet.es/es/eltiempo/prediccion/avisos?w=mna&l=' + cod_zona) if cod_zona else ('https://www.' + 'aemet.es/es/eltiempo/prediccion/avisos?w=hoy&p=6709')
                alertas.append({
                    "tipo": "alerta",
                    "categoria": "Alertas",
                    "titulo": "🌦️ AEMET: " + titulo,
                    "descripcion": desc_limpia or "Aviso meteorológico activo oficial de AEMET.",
                    "accion": "Ver detalle aviso AEMET ↗",
                    "enlace": enlace,
                    "ambito": "Burgos",
                    "fecha": hoy_str,
                    "tiempo_real": True
                })
    except Exception as e:
        print(f"⚠️ Error obteniendo AEMET: {e}")
    return alertas

def obtener_alertas_dgt():
    """Obtiene incidencias de tráfico activas de DGT (DATEX2 v3.7) en Burgos y vías clave."""
    alertas = []
    vistas = set()
    url = "https://nap." + "dgt.es/datex2/v3/dgt/SituationPublication/datex2_v37.xml"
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
        headers = {'User-Agent': 'Mozilla/5.0 (EscudoCiudadano/1.0)', 'Accept-Encoding': 'gzip'}
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=25) as r:
            raw = r.read()
            if r.info().get('Content-Encoding') == 'gzip':
                raw = gzip.decompress(raw)
            root = ET.fromstring(raw)
            hoy_str = datetime.now(ZoneInfo("Europe/Madrid")).strftime('%Y-%m-%d')
            for rec in root.iter():
                if not rec.tag.endswith('situationRecord'):
                    continue
                prov = next((el.text.strip() for el in rec.iter() if el.tag.endswith('province') and el.text), '')
                road = next((el.text.strip() for el in rec.iter() if (el.tag.endswith('roadName') or el.tag.endswith('roadNumber')) and el.text), '')
                muni = next((el.text.strip() for el in rec.iter() if el.tag.endswith('municipality') and el.text), '')
                # Filtrar provincia de Burgos o paso directo de AP-1 / N-1 por Miranda/Álava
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
                causa = traducciones.get(causa_raw, causa_raw)
                km = next((el.text.strip() for el in rec.iter() if el.tag.endswith('kilometerPoint') and el.text), '')
                lat = next((el.text.strip() for el in rec.iter() if el.tag.endswith('latitude') and el.text), '')
                lon = next((el.text.strip() for el in rec.iter() if el.tag.endswith('longitude') and el.text), '')
                via_txt = road if road else 'Carretera'
                lugar_txt = f"{muni} ({prov})" if muni else prov
                km_txt = f" · km {km}" if km else ""
                titulo = f"🚗 DGT {via_txt}: {causa} en {lugar_txt}"
                if titulo in vistas:
                    continue
                vistas.add(titulo)
                enlace_dgt = ("https://" + "www.google.com/maps?q=" + lat + "," + lon + "&z=15") if (lat and lon) else ("https://" + "infocar.dgt" + ".es/etraffic/")
                accion_dgt = "Ver punto exacto en mapa ↗" if (lat and lon) else "Ver mapa tráfico DGT ↗"
                alertas.append({
                    "tipo": "alerta",
                    "categoria": "Alertas",
                    "titulo": titulo,
                    "descripcion": f"Incidencia activa registrada por DGT en {via_txt}{km_txt} ({lugar_txt}).",
                    "accion": accion_dgt,
                    "enlace": enlace_dgt,
                    "ambito": "Burgos",
                    "fecha": hoy_str,
                    "tiempo_real": True
                })
                if len(alertas) >= 8:
                    break
    except Exception as e:
        print(f"⚠️ Error obteniendo DGT: {e}")
    return alertas

def obtener_datos():
    # 1. Cargar existentes válidos
    items_existentes, enlaces_vistos = cargar_contenido_existente()
    print(f"📦 Items existentes válidos (<30d): {len(items_existentes)}")
    
    datos = []
    temporales = []
    
    # 2. Añadir guías fijas
    datos.extend(GUIAS_FIJAS)
    for g in GUIAS_FIJAS:
        enlaces_vistos.add(g['enlace'])
    
    # 3. Añadir ayudas fijas (Bono Social + Convocatorias CyL)
    datos.extend(AYUDAS_FIJAS)
    for a in AYUDAS_FIJAS:
        enlaces_vistos.add(a['enlace'])
    
    # 3b. Añadir alertas en tiempo real de AEMET y DGT (siempre arriba en Alertas)
    alertas_aemet = obtener_alertas_aemet()
    alertas_dgt = obtener_alertas_dgt()
    print(f"🌦️ Alertas AEMET activas (Burgos): {len(alertas_aemet)} | 🚗 DGT activas: {len(alertas_dgt)}")
    datos.extend(alertas_aemet)
    datos.extend(alertas_dgt)

    # 4. Añadir items existentes válidos (ya filtrados < 30 días)
    datos.extend(items_existentes)
    
    # 5. Consultar RSS para nuevos items
    ahora = datetime.now()
    limite_fecha = ahora - timedelta(days=DIAS_MAX_ANTIGUEDAD)
    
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
                xml_data = response.read()
                xml_str = xml_data.decode('utf-8', errors='ignore')
                xml_str = xml_str.lstrip('\ufeff\x00\x01\x02\x03\x04\x05\x06\x07\x08\x0b\x0c\x0e\x0f\x10\x11\x12\x13\x14\x15\x16\x17\x18\x19\x1a\x1b\x1c\x1d\x1e\x1f')
                xml_str = re.sub(r'[^\x09\x0A\x0D\x20-\x7E\x80-\xFF]', '', xml_str)
                xml_str = ''.join(ch for ch in xml_str if ord(ch) >= 32 or ch in '\n\r\t')
                root = ET.fromstring(xml_str)
                
                for item in root.findall('.//item'):
                    title_elem = item.find('title')
                    link_elem = item.find('link')
                    pub_elem = item.find('pubDate')
                    
                    if title_elem is not None and link_elem is not None:
                        title = html.unescape(title_elem.text.strip()) if title_elem.text else ""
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
                            
                            # FILTRO 1: Feeds CON fecha -> descartar > 30 días
                            if feed.get('tiene_fecha', True):
                                if fecha_item == datetime.min or fecha_item < limite_fecha:
                                    continue
                            
                            # FILTRO 2: Feeds SIN fecha (Ayudas CyL) -> solo años 2026/2027
                            else:
                                if not es_anio_aceptado(title):
                                    continue
                            
                            temporales.append({
                                "tipo": feed['tipo'],
                                "categoria": feed['categoria'],
                                "titulo": title,
                                "descripcion": f"Publicado el {pub[:16]}" if pub else "Actualidad oficial",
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
        for item in items[:MAX_POR_CATEGORIA]:
            fecha_obj = item.pop('_fecha', None)
            if fecha_obj and hasattr(fecha_obj, 'strftime'):
                item['fecha'] = fecha_obj.strftime('%Y-%m-%d')
            if item.get('descripcion', '').startswith('Publicado el '):
                item['descripcion'] = 'Aviso oficial publicado en fuente verificada.'
            datos.append(item)
    
    ahora_es = datetime.now(ZoneInfo("Europe/Madrid")).strftime("%d-%m-%y %H:%M")
    return {"ultima_actualizacion": ahora_es, "contenido": datos}

def guardar_datos(datos):
    with open(CONTENIDO_FILE, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)

if __name__ == '__main__':
    print(f"🔄 Actualizando datos... ({datetime.now().strftime('%Y-%m-%d %H:%M')})")
    data = obtener_datos()
    guardar_datos(data)
    total = len(data['contenido'])
    print(f"✅ Contenido actualizado: {total} elementos guardados.")
    cats = {}
    for item in data['contenido']:
        c = item['categoria']
        cats[c] = cats.get(c, 0) + 1
    print("📊 Por categoría:", cats)
    print("🔗 Enlaces únicos:", len(set(i['enlace'] for i in data['contenido'] if i.get('enlace'))))