import os, glob, json, subprocess, math, wave, struct
from PIL import Image, ImageDraw, ImageFont, ImageFilter

os.makedirs("escenas", exist_ok=True); os.makedirs("audio", exist_ok=True); os.makedirs("clips", exist_ok=True)
fotos = [f for f in sorted(glob.glob("fotos_miranda/*")) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and "escudo" not in os.path.basename(f).lower()]
icono_path = "icono_hd.png" if os.path.exists("icono_hd.png") else None
actos = json.load(open("actos.json", encoding="utf-8"))

F_TAG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 24)
F_TIT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 50)
F_SUB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 29)
F_BUL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
F_PAU = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)

TOQUES = {3:("capturas_app/02_alertas.png",0.13,0.955),4:("capturas_app/01_urgencias.png",0.38,0.955),5:("capturas_app/02_alertas.png",0.63,0.955),6:("capturas_app/03_ayudas.png",0.87,0.955),7:("capturas_app/04_miranda.png",0.5,0.2238),8:("capturas_app/04_miranda.png",0.8216,0.1537),9:("capturas_app/01_urgencias.png",0.1784,0.1537)}
def pt_px(nx, ny): return int(1310 + 445 * nx), int(55 + 970 * ny)
def animar_paso(fr, p_ini, p_fin, t_loc, t_mov=1.0, circ=True, dur_vis=1.9):
    if t_loc < 0 or t_loc > dur_vis: return
    p = min(1.0, t_loc / max(0.05, t_mov)); e = 1.0 - (1.0 - p) ** 3
    dibujar_mano(fr, int(p_ini[0] + (p_fin[0] - p_ini[0])*e), int(p_ini[1] + (p_fin[1] - p_ini[1])*e), circulo=(circ and p >= 0.75))
def dibujar_mano(canvas, cx, cy, circulo=True):
    d = ImageDraw.Draw(canvas)
    if circulo:
        d.ellipse([cx-15, cy-15, cx+15, cy+15], outline=(34,197,94,160), width=4)
        d.ellipse([cx-10, cy-10, cx+10, cy+10], fill=(34,197,94,75), outline=(34,197,94,255), width=5)
    x, y = cx+6, cy+8
    d.polygon([(x,y),(x+12,y),(x+12,y+26),(x+22,y+22),(x+24,y+32),(x+32,y+26),(x+34,y+36),(x+41,y+31),(x+41,y+54),(x+32,y+68),(x+8,y+68),(x-6,y+52),(x-12,y+40),(x-4,y+34),(x,y+42)], fill=(255,255,255,252), outline=(15,23,42,255))
def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def crear_escena(acto, foto_bg):
    bg = Image.open(foto_bg).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS).filter(ImageFilter.GaussianBlur(radius=3))
    canvas = Image.alpha_composite(bg.convert("RGBA"), Image.new("RGBA", (1920, 1080), (15, 23, 42, 165)))
    draw = ImageDraw.Draw(canvas)
    has_cap = bool(acto["captura"] and os.path.exists(acto["captura"]))
    max_w = 980 if has_cap else 1180
    tit_l = wrap(draw, acto["titulo"], F_TIT, max_w)
    sub_l = wrap(draw, acto["subtitulo"], F_SUB, max_w)
    bul_l = [wrap(draw, b, F_BUL, max_w - 42) for b in acto["bullets"]]
    # Calcular altura exacta del contenido + margen limpio
    h_box = 52 + 44 + len(tit_l)*62 + 14 + len(sub_l)*40 + 28 + sum(len(bl)*38 + 16 for bl in bul_l) + 36
    x0 = 90 if has_cap else 150
    x1 = 1210 if has_cap else 1770
    y0 = max(90, (1080 - h_box) // 2)
    y1 = y0 + h_box
    draw.rounded_rectangle([x0, y0, x1, y1], radius=28, fill=(15, 23, 42, 224), outline=(56, 189, 248, 215), width=3)

    tx = x0 + 52
    y = y0 + 46
    draw.text((tx, y), acto["tag"], fill=(56, 189, 248, 255), font=F_TAG); y += 44
    for l in tit_l: draw.text((tx, y), l, fill=(255, 255, 255, 255), font=F_TIT); y += 62
    y += 14
    for l in sub_l: draw.text((tx, y), l, fill=(203, 213, 225, 255), font=F_SUB); y += 40
    y += 28
    for bl in bul_l:
        draw.rounded_rectangle([tx, y + 6, tx + 20, y + 26], radius=6, fill=(34, 197, 94, 255))
        for l in bl: draw.text((tx + 36, y), l, fill=(241, 245, 249, 255), font=F_BUL); y += 38
        y += 16

    if has_cap:
        mx, my, mw, mh = 1310, 55, 445, 970
        draw.rounded_rectangle([mx-14, my-14, mx+mw+14, my+mh+14], radius=54, fill=(30, 41, 59, 255), outline=(148, 163, 184, 220), width=4)
        cap = Image.open(acto["captura"]).convert("RGBA").resize((mw, mh), Image.Resampling.LANCZOS)
        mask = Image.new("L", (mw, mh), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, mw, mh], radius=42, fill=255)
        canvas.paste(cap, (mx, my), mask)
    elif icono_path:
        ico_s = 230
        ico = Image.open(icono_path).convert("RGBA").resize((ico_s, ico_s), Image.Resampling.LANCZOS)
        mask = Image.new("L", (ico_s, ico_s), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, ico_s, ico_s], radius=46, fill=255)
        ix = x1 - ico_s - 65
        iy = y0 + (h_box - ico_s) // 2
        canvas.paste(ico, (ix, iy), mask)
        draw.rounded_rectangle([ix, iy, ix + ico_s, iy + ico_s], radius=46, outline=(255, 255, 255, 200), width=3)

    out = f"escenas/acto_{acto['id']:02d}.png"
    canvas.convert("RGB").save(out)
    return out

def render_pausa_sedosa(idx, texto, foto_bg, dur=6.0, fps=30):
    base = Image.open(foto_bg).convert("RGB")
    bw, bh = base.size
    # Ajustar proporción 16:9 con margen extra para zoom subpíxel real
    target_r = 16 / 9
    if bw / bh > target_r:
        nw = int(bh * target_r); base = base.crop(((bw - nw)//2, 0, (bw + nw)//2, bh))
    else:
        nh = int(bw / target_r); base = base.crop((0, (bh - nh)//2, bw, (bh + nh)//2))
    base = base.resize((2160, 1215), Image.Resampling.LANCZOS)

    # Preparar cartel ajustado al ancho exacto del texto
    tmp_d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = tmp_d.textlength(texto, font=F_PAU)
    box_w = int(tw + 110)
    bx0 = (1920 - box_w) // 2

    clip_path = f"clips/c_{idx:02d}_0_pausa.mp4"
    cmd = [
        "ffmpeg", "-nostdin", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", "1920x1080", "-pix_fmt", "rgb24", "-r", str(fps), "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono",
        "-vf", f"fade=t=in:st=0:d=0.7,fade=t=out:st={dur-0.7}:d=0.7",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(dur), clip_path
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    total_f = int(dur * fps)
    for f in range(total_f):
        prog = f / max(1, total_f - 1)
        scale = 1.0 + 0.045 * prog
        cw, ch = 1920 / scale, 1080 / scale
        cx, cy = (2160 - cw) / 2.0, (1215 - ch) / 2.0
        frame = base.transform((1920, 1080), Image.Transform.EXTENT, (cx, cy, cx + cw, cy + ch), Image.Resampling.BICUBIC).convert("RGBA")
        draw = ImageDraw.Draw(frame)
        draw.rounded_rectangle([bx0, 915, bx0 + box_w, 1002], radius=22, fill=(15, 23, 42, 215), outline=(56, 189, 248, 210), width=2)
        draw.text((bx0 + 55, 939), texto, fill=(255, 255, 255, 255), font=F_PAU)
        proc.stdin.write(frame.convert("RGB").tobytes())
    proc.stdin.close(); proc.wait()
    return clip_path

def dur_aud(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", p]).decode().strip())

clips = []
clips.append(render_pausa_sedosa(0, "Miranda al Día · Toda tu ciudad en un solo lugar", fotos[0], dur=2.5))
for i, acto in enumerate(actos):
    if acto["pausa_antes"]:
        clips.append(render_pausa_sedosa(acto["id"], acto["pausa_antes"], fotos[i % len(fotos)], dur=6.0))
    img_path = crear_escena(acto, fotos[(i + 5) % len(fotos)])
    aud_path = f"audio/acto_{acto['id']:02d}.mp3"
    voz_id = acto.get("genero_voz", "es-ES-AlvaroNeural")
    custom_mp3 = f"voces_reales/acto_{acto['id']:02d}.mp3"
    if os.path.exists(custom_mp3):
        subprocess.run(["ffmpeg", "-nostdin", "-y", "-i", custom_mp3, "-af", "acompressor=threshold=-18dB:ratio=2.5:attack=15:release=180,loudnorm=I=-16:TP=-1.5:LRA=7:linear=true", "-ar", "44100", "-ac", "1", aud_path], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        subprocess.run(["edge-tts", "--voice", voz_id, "--rate=-2%", "--text", acto["voz"], "--write-media", aud_path], check=True)
    dur_c = round(dur_aud(aud_path) + 4.5, 2)
    c_path = f"clips/c_{acto['id']:02d}_1_acto.mp4"
    pts = json.load(open("puntos_extra.json", encoding="utf-8"))
    if acto["id"] in (2, 3, 4, 5, 6, 7, 8, 9):
        aid = acto["id"]
        proc = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-f", "rawvideo", "-vcodec", "rawvideo", "-s", "1920x1080", "-pix_fmt", "rgb24", "-r", "30", "-i", "-", "-i", aud_path, "-filter_complex", f"[0:v]fade=t=in:st=0:d=0.6,fade=t=out:st={dur_c-0.6}:d=0.6[v];[1:a]adelay=900|900,apad=pad_dur=3.0,atrim=0:{dur_c},aresample=44100[a]", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", str(dur_c), c_path], stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tot_f = int(dur_c * 30); bg_f = fotos[(i + 5) % len(fotos)]
        sc = lambda cap: Image.open(crear_escena(dict(acto, captura=cap), bg_f)).convert("RGBA")

        if aid == 2:
            vistas = [sc(c) for c in ("capturas_app/01_urgencias.png", "capturas_app/02_alertas.png", "capturas_app/03_ayudas.png", "capturas_app/04_miranda.png", "capturas_app/06_perfil_media.png")]
            for f in range(tot_f):
                idx_v = int((f / 30.0) / 3.0) % len(vistas)
                proc.stdin.write(vistas[idx_v].convert("RGB").tobytes())

        elif aid == 3:
            b0, b1 = sc("capturas_app/02_alertas.png"), sc("capturas_app/01_urgencias_tel.png")
            pb, pc = pt_px(*pts["nav_urg"]), pt_px(*pts["tel_ico"])
            for f in range(tot_f):
                t = f / 30.0; fr = b0.copy() if t < 2.2 else b1.copy()
                if t < 2.2: animar_paso(fr, (pb[0]+90, pb[1]+90), pb, t)
                elif t >= dur_c - 5.2: animar_paso(fr, pb, pc, t - (dur_c - 5.2), dur_vis=2.4)
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 4:
            b0, b1, b2 = sc("capturas_app/01_urgencias.png"), sc("capturas_app/02_alertas.png"), sc("capturas_app/tiempo.jpg")
            pb, pt = pt_px(*pts["nav_alr"]), pt_px(*pts["tiempo"])
            for f in range(tot_f):
                t = f / 30.0
                if t < 2.2: fr = b0.copy(); animar_paso(fr, (pb[0]+90, pb[1]+90), pb, t)
                elif t < dur_c * 0.78:
                    fr = b1.copy()
                    if t >= dur_c * 0.54: animar_paso(fr, pb, pt, t - dur_c * 0.54, circ=False)
                else: fr = b2.copy()
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 5:
            b0, b1 = sc("capturas_app/02_alertas.png"), sc("capturas_app/03_ayudas.png")
            pb = pt_px(*pts["nav_ayu"]); areas = [pt_px(*x) for x in pts["ayu_areas"]]
            for f in range(tot_f):
                t = f / 30.0
                if t < 2.2: fr = b0.copy(); animar_paso(fr, (pb[0]+90, pb[1]+90), pb, t)
                else:
                    fr = b1.copy()
                    if t >= 3.2:
                        idx_a = min(len(areas)-1, int((t - 3.2) / 1.4))
                        p_ant = pb if idx_a == 0 else areas[idx_a - 1]
                        animar_paso(fr, p_ant, areas[idx_a], (t - 3.2) - idx_a * 1.4, 0.7, dur_vis=1.35)
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 6:
            b0, b1, b2, b3 = sc("capturas_app/03_ayudas.png"), sc("capturas_app/04_miranda.png"), sc("capturas_app/globos.png"), sc("capturas_app/nueva.png")
            pb, pn = pt_px(*pts["nav_mir"]), pt_px(*pts["nueva_verde"]); m_areas = [pt_px(*x) for x in pts["mir_areas"]]
            for f in range(tot_f):
                t = f / 30.0
                if t < 2.2: fr = b0.copy(); animar_paso(fr, (pb[0]-80, pb[1]+90), pb, t)
                elif t < dur_c * 0.44:
                    fr = b1.copy()
                    if t >= 2.8:
                        idx_m = min(len(m_areas)-1, int((t - 2.8) / 1.2))
                        p_ant = pb if idx_m == 0 else m_areas[idx_m - 1]
                        animar_paso(fr, p_ant, m_areas[idx_m], (t - 2.8) - idx_m * 1.2, 0.65, dur_vis=1.15)
                elif t < dur_c * 0.72: fr = b2.copy()
                else: fr = b3.copy(); animar_paso(fr, (pn[0]+110, pn[1]+100), pn, t - dur_c * 0.72, dur_vis=2.4)
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 7:
            b0, b1 = sc("capturas_app/04_miranda.png"), sc("capturas_app/05_buscador.png")
            pb, pw = pt_px(*pts["buscador"]), pt_px(*pts["whatsapp"]); t_in = dur_c * 0.36
            for f in range(tot_f):
                t = f / 30.0
                if t < t_in + 1.8:
                    fr = b0.copy()
                    if t >= t_in: animar_paso(fr, (pb[0]+110, pb[1]+120), pb, t - t_in, dur_vis=1.75)
                else:
                    fr = b1.copy()
                    if t >= dur_c * 0.68: animar_paso(fr, pb, pw, t - dur_c * 0.68, dur_vis=2.2)
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 8:
            b0, b1, b2 = sc("capturas_app/04_miranda.png"), sc("capturas_app/06_perfil_media.png"), sc("capturas_app/06_perfil_grande.png")
            pb = pt_px(*pts["perfil"])
            pm, pg_pt = pt_px(*pts["perf_media"]), pt_px(*pts["perf_grande"])
            acts = [pt_px(*x) for x in pts["perf_act"]]
            locks = [pt_px(*x) for x in pts["perf_lock"]]
            t_vis = dur_c * 0.16; t_grd = dur_c * 0.28; t_si = dur_c * 0.44; t_no = dur_c * 0.68
            for f in range(tot_f):
                t = f / 30.0
                if t < 2.2:
                    fr = b0.copy(); animar_paso(fr, (pb[0]-90, pb[1]+110), pb, t)
                elif t < t_grd:
                    fr = b1.copy()
                    if t >= t_vis: animar_paso(fr, pb, pm, t - t_vis, 0.8, dur_vis=2.0)
                else:
                    fr = b2.copy()
                    if t >= t_no:
                        idx_l = min(1, int((t - t_no) / 1.3))
                        p_ant = acts[-1] if idx_l == 0 else locks[0]
                        animar_paso(fr, p_ant, locks[idx_l], (t - t_no) - idx_l * 1.3, 0.65, dur_vis=1.25)
                    elif t >= t_si:
                        idx_a = min(2, int((t - t_si) / 1.1))
                        p_ant = pg_pt if idx_a == 0 else acts[idx_a - 1]
                        animar_paso(fr, p_ant, acts[idx_a], (t - t_si) - idx_a * 1.1, 0.6, dur_vis=1.05)
                    elif t < t_grd + 1.8:
                        animar_paso(fr, pm, pg_pt, t - t_grd, 0.7, dur_vis=1.8)
                proc.stdin.write(fr.convert("RGB").tobytes())

        elif aid == 9:
            b0, b1 = sc("capturas_app/01_urgencias.png"), sc("capturas_app/07_buzon.png")
            pb = pt_px(*pts["buzon"]); t_in = dur_c * 0.34
            for f in range(tot_f):
                t = f / 30.0
                if t < t_in + 1.8:
                    fr = b0.copy()
                    if t >= t_in: animar_paso(fr, (pb[0]+100, pb[1]+110), pb, t - t_in, dur_vis=1.75)
                else: fr = b1.copy()
                proc.stdin.write(fr.convert("RGB").tobytes())

        proc.stdin.close(); proc.wait()
        clips.append(c_path); print(f"✅ Acto {aid}/10 v8 listo ({dur_c:.1f}s)"); continue
    subprocess.run([
        "ffmpeg", "-nostdin", "-y", "-loop", "1", "-i", img_path, "-i", aud_path,
        "-filter_complex",
        f"[0:v]fade=t=in:st=0:d=0.7,fade=t=out:st={dur_c-0.7}:d=0.7[v];"
        f"[1:a]adelay=1200|1200,apad=pad_dur=3.5,atrim=0:{dur_c},aresample=44100[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-t", str(dur_c), c_path
    ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    clips.append(c_path)
    print(f"✅ Acto {acto['id']}/10 listo ({dur_c:.1f}s)")

with open("clips/lista.txt", "w") as f:
    for c in clips: f.write(f"file '{os.path.abspath(c)}'\n")

subprocess.run(["ffmpeg", "-nostdin", "-y", "-f", "concat", "-safe", "0", "-i", "clips/lista.txt", "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "44100", "-ac", "1", "clips/sin_musica.mkv"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
total_dur = dur_aud("clips/sin_musica.mkv")

sr = 44100
acordes = [(261.63,329.63,392.00,130.81),(220.00,261.63,329.63,110.00),(174.61,220.00,261.63,87.31),(196.00,246.94,293.66,98.00),(261.63,329.63,392.00,130.81),(174.61,220.00,261.63,87.31),(146.83,174.61,220.00,73.42),(196.00,246.94,293.66,98.00)]
ciclo = len(acordes) * 4.0
with wave.open("audio/charanga_completa.wav", "w") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
    buf = bytearray()
    for i in range(int(sr * (total_dur + 2.0))):
        t = i / sr; tc = t % ciclo; idx_a = int(tc // 4.0); ta = tc % 4.0
        f1, f2, f3, fb = acordes[idx_a]
        env = 0.65 + 0.35 * math.sin(math.pi * (ta / 4.0))
        pad = (math.sin(2*math.pi*f1*t) + 0.75*math.sin(2*math.pi*f2*t) + 0.65*math.sin(2*math.pi*f3*t)) * 0.14 * env
        bajo = math.sin(2*math.pi*fb*t) * 0.11 * (0.7 + 0.3 * math.cos(math.pi * (ta / 4.0)))
        arp = math.sin(2*math.pi*[f1*2,f2*2,f3*2,f2*2][int(ta*2)%4]*t) * math.exp(-((ta*2)%1.0)*3.5) * 0.045
        val = max(-0.95, min(0.95, pad + bajo + arp))
        buf.extend(struct.pack("<h", int(val * 32767)))
    wf.writeframes(buf)

subprocess.run(["ffmpeg", "-nostdin", "-y", "-i", "clips/sin_musica.mkv", "-i", "audio/charanga_completa.wav", "-filter_complex", f"[1:a]afade=t=in:st=0:d=2.0,afade=t=out:st={max(0.5,total_dur-2.5)}:d=2.5,volume=0.19[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=2[aout]", "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "Presentacion_Miranda_al_Dia_FullHD.mp4"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print(f"🎬 VÍDEO V5 GENERADO: Presentacion_Miranda_al_Dia_FullHD.mp4 ({total_dur:.1f}s)")
