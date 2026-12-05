"""Motor de render del Profesor Pulso. Uso: python3 motor.py reel05 [t1 t2 ...]"""
import json, math, os, subprocess, sys, wave, struct, importlib.util
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profesor_pulso as P
from PIL import ImageFont

REEL = os.path.abspath(sys.argv[1])
spec = importlib.util.spec_from_file_location("reel", f"{REEL}/reel.py")
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
FPS = 30
TL = json.load(open(f"{REEL}/timeline.json"))
TOTAL = TL["total"]
SEG = {s["id"]: s for s in TL["segs"]}
SEGS = TL["segs"]
NAVY, GREEN, WHITE = P.NAVY, P.GREEN, P.WHITE
GOLD = "#F2C14E"
RED = "#D9534F"
FONT_FILE = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Regular.ttf"
BOARD_X, BOARD_Y0, BOARD_STEP = 112, 345, 112
BOARD_MAXW = 880
first_profe = next(s for s in SEGS if s["escena"] == "profe")
first_cierre = next(s for s in SEGS if s["escena"] == "cierre")
T_PROFE = first_profe["t0"] - 0.35
T_CIERRE = first_cierre["t0"] - 0.35
FADE = 0.35


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back_out(x):
    x = max(0.0, min(1.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
def marked(txt, base, hl):
    out = []
    for k, part in enumerate(txt.split("*")):
        if part:
            out.append(f'<tspan fill="{hl if k % 2 else base}">{esc(part)}</tspan>')
    return "".join(out)

# ---------- boca ----------
def rms_frames():
    w = wave.open(f"{REEL}/audio/voz_completa.wav")
    sr, n = w.getframerate(), w.getnframes()
    data = struct.unpack(f"<{n}h", w.readframes(n)); hop = sr // FPS; out = []
    for f in range(int(TOTAL * FPS) + 2):
        ch = data[f * hop:(f + 1) * hop] or [0]
        out.append(math.sqrt(sum(x * x for x in ch) / len(ch)))
    return out
RMS = rms_frames(); THR = max(RMS) * 0.12

# ---------- subtítulos ----------
def parse_sub(txt):
    words, pending = [], ""
    for k, part in enumerate(txt.split("*")):
        for w in part.split():
            if w in ("¿", "¡"):
                pending += w; continue
            if words and all(ch in "?!.,:;" for ch in w):
                pw, ph = words[-1]; words[-1] = (pw + w, ph); continue
            words.append((pending + w, k % 2 == 1)); pending = ""
    return words
def subtitle_svg(t):
    for s in SEGS:
        for c in s["chunks"]:
            if c["t0"] - 0.02 <= t < c["t1"]:
                sc = 0.9 + 0.1 * back_out((t - c["t0"]) / 0.12)
                return (f'<g transform="translate(540 1551) scale({sc:.3f}) translate(-540 -1551)">'
                        f'{P._subtitulo(parse_sub(c["txt"]))}</g>')
    return ""

# ---------- fondo del gancho ----------
def grid_bg(t):
    out = [f'<rect width="1080" height="1920" fill="{NAVY}"/>']
    for x in range(0, 1081, 90):
        out.append(f'<line x1="{x}" y1="0" x2="{x}" y2="980" stroke="#1E3560" stroke-width="2"/>')
    for y in range(0, 981, 90):
        out.append(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1E3560" stroke-width="2"/>')
    hz = 980
    out.append(f'<rect x="0" y="{hz}" width="1080" height="{1920-hz}" fill="#0C1A33"/>')
    for k in range(-12, 13):
        out.append(f'<line x1="540" y1="{hz}" x2="{540+k*160}" y2="1920" stroke="{GREEN}" stroke-opacity="0.35" stroke-width="2"/>')
    off = (t * 0.6) % 1
    for k in range(12):
        p = (k + off) / 12; y = hz + (1920 - hz) * p * p
        out.append(f'<line x1="0" y1="{y:.1f}" x2="1080" y2="{y:.1f}" stroke="{GREEN}" stroke-opacity="0.35" stroke-width="2"/>')
    out.append(f'<line x1="0" y1="{hz}" x2="1080" y2="{hz}" stroke="{GREEN}" stroke-width="3"/>')
    return "".join(out)

OFFSET = TL.get("offset", 0.0)
def chunk_t(seg_id, idx):
    """tiempo de un trozo en el reloj local del gancho del tema (sin el pre-gancho)"""
    return SEG[seg_id]["chunks"][idx]["t0"] - OFFSET
def pre_t(idx):
    return SEG["g0"]["chunks"][idx]["t0"]

def building(cx, by, s=1.0):
    w, h = 250, 330; x0, y0 = cx - w / 2, by - h
    win = "".join(f'<rect x="{x0+26+c*52}" y="{y0+40+r*54}" width="30" height="34" rx="4" fill="#9FB3D6"/>'
                  for r in range(5) for c in range(4))
    return (f'<g transform="translate({cx} {by}) scale({s:.3f}) translate({-cx} {-by})">'
            f'<rect x="{x0-10}" y="{y0-18}" width="{w+20}" height="26" rx="6" fill="#C9D3E6"/>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="#EEF2F8"/>' + win +
            f'<rect x="{cx-26}" y="{by-62}" width="52" height="62" rx="5" fill="{GREEN}"/></g>')

def pill(cx, y, txt, s=1.0, fill=WHITE, fg=NAVY, stroke=GREEN, size=52):
    w = max(220, len(txt) * size * 0.62 + 60)
    return (f'<g transform="translate({cx} {y}) scale({s:.3f}) translate({-cx} {-y})">'
            f'<rect x="{cx-w/2}" y="{y-size*0.95}" width="{w}" height="{size*1.65}" rx="{size*0.35}" fill="{fill}" stroke="{stroke}" stroke-width="6"/>'
            f'<text x="{cx}" y="{y+size*0.3}" font-family="Poppins" font-weight="700" font-size="{size}" fill="{fg}" text-anchor="middle">{esc(txt)}</text></g>')

def coin(x, y, s=1.0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.2f})"><circle r="34" fill="{GOLD}" stroke="#C99A2E" stroke-width="5"/>'
            f'<text y="14" font-family="Poppins" font-weight="700" font-size="38" fill="#8A6414" text-anchor="middle">€</text></g>')

def bank(cx, by):
    cols = "".join(f'<rect x="{cx-95+k*50}" y="{by-170}" width="28" height="140" fill="#C9D3E6"/>' for k in range(4))
    return (f'<path d="M{cx-130},{by-170} L{cx},{by-250} L{cx+130},{by-170} Z" fill="#E9EDF5"/>' + cols +
            f'<rect x="{cx-130}" y="{by-30}" width="260" height="30" fill="#E9EDF5"/>')

def heart(cx, cy, s=1.0, color=RED):
    return (f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">'
            f'<path d="M0,30 C-70,-20 -45,-80 0,-45 C45,-80 70,-20 0,30 Z" fill="{color}" stroke="#FFFFFF" stroke-width="5"/></g>')

# ---------- ganchos del tema ----------
def hook_globo(t):
    out = [grid_bg(t)]
    t_trampa = chunk_t("h2", 1)
    cx, cy = 540, 640
    r = 270 * back_out(t / 0.6)
    if t > t_trampa:
        p = (t - t_trampa) / 0.9
        r = 270 - 70 * ease(p)
        cx += 10 * math.sin(t * 60) * (1 - ease(p))
    out.append(f'<path d="M{cx},{cy+r} Q{cx-40},{cy+r+180} {cx+10},{cy+r+380}" stroke="#C9D3E6" stroke-width="5" fill="none"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.88:.1f}" ry="{r:.1f}" fill="{GREEN}"/>')
    out.append(f'<path d="M{cx-14},{cy+r} L{cx+14},{cy+r} L{cx},{cy+r+22} Z" fill="#3A9A37"/>')
    out.append(f'<ellipse cx="{cx-r*0.35:.1f}" cy="{cy-r*0.45:.1f}" rx="{r*0.16:.1f}" ry="{r*0.26:.1f}" fill="#FFFFFF" opacity="0.35"/>')
    fs = r * 0.62
    lab = "8 %" if t < t_trampa + 0.3 else "8 %?"
    out.append(f'<text x="{cx}" y="{cy+fs*0.35:.1f}" font-family="Poppins" font-weight="700" font-size="{fs:.1f}" fill="{WHITE}" text-anchor="middle">{lab}</text>')
    tags = [("IBI", -1, 420), ("COMUNIDAD", 1, 560), ("VACÍOS", -1, 760)]
    for k, (lbl, side, y) in enumerate(tags):
        t0 = t_trampa - 0.2 + k * 0.25
        if t < t0: continue
        p = ease((t - t0) / 0.35)
        x_end = cx + side * (r * 0.8)
        x = (540 + side * 700) + (x_end - (540 + side * 700)) * p
        out.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x + side*140:.1f}" y2="{y}" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
        out.append(f'<path d="M{x:.1f},{y} l{side*30},-14 l0,28 z" fill="{RED}"/>')
        out.append(pill(x + side * 230, y + 15, lbl, 1, fill=RED, fg=WHITE, stroke=RED, size=36))
    return "".join(out)

def hook_monedas(t):
    out = [grid_bg(t)]
    hx, hb = 540, 1180
    out.append(building(hx, hb, back_out(t / 0.5)))
    out.append(pill(hx, 760, "TU PISO", back_out((t - 0.2) / 0.4), size=44))
    out.append(bank(900, 1180))
    out.append(pill(900, 860, "BANCO", back_out((t - 0.4) / 0.4), size=36))
    out.append(pill(170, 860, "INQUILINO", back_out((t - 0.4) / 0.4), size=36))
    for k in range(6):
        ph = ((t * 0.9) + k / 6) % 1
        if t < 0.6: break
        out.append(coin(80 + (hx - 160 - 80) * ph, 1000 - 60 * math.sin(ph * math.pi)))
        if k % 2 == 0:
            out.append(coin(hx + 160 + (900 - 60 - hx - 160) * ph, 1000 - 60 * math.sin(ph * math.pi), 0.8))
    t_din = chunk_t("h2", 1)
    if t > t_din:
        n = min(6, int((t - t_din) / 0.25) + 1)
        for k in range(n):
            out.append(coin(hx - 70 + (k % 3) * 70, 1290 - (k // 3) * 40))
        out.append(pill(hx, 1420, "+ DINERO CADA MES", back_out((t - t_din) / 0.3), fill=GREEN, fg=WHITE, stroke=GREEN, size=40))
    return "".join(out)

def hook_crono(t):
    out = [grid_bg(t)]
    cx, cy, r = 540, 560, 230
    s = back_out(t / 0.5)
    t_start = chunk_t("h2", 0)
    rem = 10.0 if t < t_start else max(0.0, 10.0 - (t - t_start) * 4.0)
    ang = 360 * rem / 10
    out.append(f'<g transform="translate({cx} {cy}) scale({s:.3f}) translate({-cx} {-cy})">')
    out.append(f'<rect x="{cx-30}" y="{cy-r-70}" width="60" height="50" rx="10" fill="#C9D3E6"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r+24}" fill="#E9EDF5"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}"/>')
    if ang > 0.5:
        a = math.radians(ang - 90); large = 1 if ang > 180 else 0
        x2, y2 = cx + (r - 20) * math.cos(a), cy + (r - 20) * math.sin(a)
        if ang >= 359.5:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r-20}" fill="{GREEN}" opacity="0.85"/>')
        else:
            out.append(f'<path d="M{cx},{cy} L{cx},{cy-r+20} A{r-20},{r-20} 0 {large} 1 {x2:.1f},{y2:.1f} Z" fill="{GREEN}" opacity="0.85"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="{WHITE}"/>')
    out.append(f'<text x="{cx}" y="{cy+45}" font-family="Poppins" font-weight="700" font-size="130" fill="{NAVY}" text-anchor="middle">{math.ceil(rem)}</text>')
    out.append('</g>')
    ay = 1150
    a_s = back_out((t - 0.5) / 0.4)
    out.append(f'<g transform="translate(540 {ay}) scale({a_s:.3f}) translate(-540 {-ay})">'
               f'<rect x="170" y="{ay-130}" width="740" height="260" rx="24" fill="{WHITE}"/>'
               f'<rect x="200" y="{ay-100}" width="200" height="200" rx="14" fill="#C9D3E6"/>'
               f'<path d="M230,{ay+40} L300,{ay-40} L370,{ay+40} Z" fill="{NAVY}"/><rect x="250" y="{ay+40}" width="100" height="40" fill="{NAVY}"/>'
               f'<text x="430" y="{ay-40}" font-family="Poppins" font-weight="500" font-size="34" fill="#6B7487">Piso en venta · Zaragoza</text>'
               f'<text x="430" y="{ay+30}" font-family="Poppins" font-weight="700" font-size="64" fill="{NAVY}">120.000 €</text>'
               f'<text x="430" y="{ay+85}" font-family="Poppins" font-weight="500" font-size="30" fill="{GREEN}">Alquiler estimado: 800 €/mes</text></g>')
    if t > 1.2:
        lx = 600 + 180 * math.sin((t - 1.2) * 1.6); ly = ay + 20 + 30 * math.cos((t - 1.2) * 2.1)
        out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="90" fill="#FFFFFF" fill-opacity="0.15" stroke="{GREEN}" stroke-width="16"/>'
                   f'<line x1="{lx+64:.1f}" y1="{ly+64:.1f}" x2="{lx+150:.1f}" y2="{ly+150:.1f}" stroke="{GREEN}" stroke-width="26" stroke-linecap="round"/>')
    return "".join(out)

def hook_sello(t):
    """Solicitud de hipoteca + sello rojo DENEGADA (errores que hacen que el banco diga que no)."""
    out = [grid_bg(t)]
    cx, cy = 540, 700
    s = back_out(t / 0.5)
    out.append(f'<g transform="translate({cx} {cy}) scale({s:.3f}) rotate(-4) translate({-cx} {-cy})">')
    out.append(f'<rect x="230" y="300" width="620" height="800" rx="22" fill="{WHITE}"/>')
    out.append(f'<rect x="230" y="300" width="620" height="120" rx="22" fill="#E9EDF5"/>')
    out.append(f'<text x="540" y="378" font-family="Poppins" font-weight="700" font-size="40" fill="{NAVY}" text-anchor="middle">SOLICITUD DE HIPOTECA</text>')
    for k in range(7):
        y = 480 + k * 80
        out.append(f'<rect x="290" y="{y}" width="{460 - (k % 3) * 70}" height="22" rx="11" fill="#C9D3E6"/>')
    out.append('</g>')
    t_no = chunk_t("h1", 3)
    if t > t_no - 0.05:
        p = ease((t - t_no + 0.05) / 0.18)
        sc = 2.2 - 1.2 * p
        out.append(f'<g transform="translate(540 760) scale({sc:.3f}) rotate(-14) translate(-540 -760)" opacity="{min(1, p*1.5):.2f}">'
                   f'<rect x="215" y="660" width="650" height="200" rx="26" fill="none" stroke="{RED}" stroke-width="18"/>'
                   f'<text x="540" y="795" font-family="Poppins" font-weight="700" font-size="100" fill="{RED}" text-anchor="middle">DENEGADA</text></g>')
        if t - t_no < 0.25:
            out.append(f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{0.25*(1-(t-t_no)/0.25):.2f}"/>')
    t_3 = chunk_t("h1", 0)
    if t >= t_3:
        out.append(pill(540, 1260, "3 ERRORES", back_out((t - t_3) / 0.3), fill=RED, fg=WHITE, stroke=RED, size=60))
    return "".join(out)

# ---------- pre-ganchos (curiosidad sin relación con el tema) ----------
def pre_tiburon(t):
    out = [grid_bg(t)]
    s = back_out(t / 0.5)
    x0, y0, w, h = 150, 470, 780, 620
    out.append(f'<g transform="translate(540 780) scale({s:.3f}) translate(-540 -780)">')
    out.append(f'<rect x="{x0-24}" y="{y0-24}" width="{w+48}" height="{h+48}" rx="40" fill="#E9EDF5"/>')
    out.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="26" fill="#2E86C9"/>')
    for k in range(7):
        yy = y0 + 60 + k * 85 + 10 * math.sin(t * 2 + k)
        out.append(f'<path d="M{x0+40},{yy:.1f} q60,-18 120,0 t120,0 t120,0 t120,0 t120,0 t120,0" stroke="#7CC3F2" stroke-width="5" fill="none" opacity="0.6"/>')
    out.append(f'<rect x="{x0+w-90}" y="{y0-60}" width="12" height="150" fill="#C9D3E6"/><rect x="{x0+w-50}" y="{y0-60}" width="12" height="150" fill="#C9D3E6"/>')
    for k in range(3):
        out.append(f'<rect x="{x0+w-90}" y="{y0-20+k*40}" width="52" height="8" fill="#C9D3E6"/>')
    t_din = pre_t(8)
    ang = t * 1.6
    fx, fy = 540 + 280 * math.cos(ang), 780 + 200 * math.sin(ang)
    if t > t_din - 0.3:
        for k, (bx, by) in enumerate([(330, 640), (700, 700), (420, 900), (760, 920)]):
            gone = t > t_din + 0.35 * (k + 1)
            if not gone:
                out.append(f'<g transform="rotate({8*math.sin(t*3+k):.1f} {bx} {by})"><rect x="{bx-55}" y="{by-30}" width="110" height="60" rx="8" fill="{GREEN}"/>'
                           f'<text x="{bx}" y="{by+14}" font-family="Poppins" font-weight="700" font-size="40" fill="{WHITE}" text-anchor="middle">€</text></g>')
    side = -1 if math.sin(ang) < 0 else 1
    out.append(f'<path d="M{fx-60*side:.1f},{fy+30:.1f} Q{fx-20*side:.1f},{fy-120:.1f} {fx+55*side:.1f},{fy+30:.1f} Z" fill="#5A6A80"/>')
    out.append(f'<path d="M{fx-110:.1f},{fy+38:.1f} q55,-14 110,0 t110,0" stroke="#FFFFFF" stroke-width="6" fill="none" opacity="0.7"/>')
    out.append('</g>')
    return "".join(out)

def pre_cohete(t):
    out = [grid_bg(t)]
    for k in range(40):
        sx, sy = (k * 137) % 1080, (k * 263) % 900
        out.append(f'<circle cx="{sx}" cy="{sy}" r="{2+k%3}" fill="#FFFFFF" opacity="{0.3+0.5*abs(math.sin(t*2+k)):.2f}"/>')
    t_go = pre_t(2)
    lift = 0 if t < t_go else 32 * (t - t_go) ** 2
    cx, by = 540, 1250 - lift
    s = back_out(t / 0.5)
    out.append(f'<g transform="translate({cx} {by}) scale({s:.3f}) translate({-cx} {-by})">')
    if t > t_go - 0.4:
        fl = 120 + 40 * math.sin(t * 40)
        out.append(f'<path d="M{cx-45},{by} Q{cx},{by+fl+60} {cx+45},{by} Z" fill="#F2C14E"/>')
        out.append(f'<path d="M{cx-25},{by} Q{cx},{by+fl} {cx+25},{by} Z" fill="#FFFFFF"/>')
    out.append(f'<path d="M{cx-90},{by-20} L{cx-150},{by+40} L{cx-90},{by-120} Z" fill="{RED}"/>')
    out.append(f'<path d="M{cx+90},{by-20} L{cx+150},{by+40} L{cx+90},{by-120} Z" fill="{RED}"/>')
    out.append(f'<path d="M{cx-90},{by} L{cx-90},{by-380} Q{cx},{by-560} {cx+90},{by-380} L{cx+90},{by} Z" fill="#EEF2F8"/>')
    out.append(f'<circle cx="{cx}" cy="{by-360}" r="42" fill="{NAVY}" stroke="#C9D3E6" stroke-width="10"/>')
    out.append(f'<rect x="{cx-80}" y="{by-250}" width="160" height="56" rx="10" fill="{GREEN}"/>'
               f'<text x="{cx}" y="{by-210}" font-family="Poppins" font-weight="700" font-size="30" fill="{WHITE}" text-anchor="middle">HIPOTECA</text>')
    out.append('</g>')
    if t > t_go:
        for k in range(8):
            ph = ((t - t_go) * 1.5 + k / 8) % 1
            out.append(f'<circle cx="{540 + (k-4)*35*ph:.1f}" cy="{1300 + 60*ph:.1f}" r="{30+60*ph:.1f}" fill="#C9D3E6" opacity="{0.5*(1-ph):.2f}"/>')
    t_q = pre_t(4)
    if t > t_q:
        out.append(pill(540, 360, "¿QUIÉN LA PAGA?", back_out((t - t_q) / 0.3), size=52))
    return "".join(out)

def pre_rayo(t):
    out = [f'<rect width="1080" height="1920" fill="#0A1528"/>', grid_bg(t).replace(f'fill="{NAVY}"', 'fill="#0A1528"', 1)]
    bx, bw, top = 380, 320, 420
    out.append(f'<rect x="{bx+130}" y="{top-120}" width="60" height="120" fill="#C9D3E6"/><rect x="{bx+155}" y="{top-220}" width="10" height="110" fill="#C9D3E6"/>')
    out.append(f'<rect x="{bx}" y="{top}" width="{bw}" height="{1250-top}" fill="#1E3560"/>')
    for r in range(13):
        for c in range(5):
            lit = (r * 7 + c * 3) % 5 != 0
            out.append(f'<rect x="{bx+24+c*58}" y="{top+30+r*60}" width="36" height="34" fill="{"#F2C14E" if lit else "#13244A"}" opacity="0.8"/>')
    strikes = [pre_t(0) + 0.3, pre_t(4), pre_t(6) + 0.2, pre_t(6) + 0.6, pre_t(7)]
    for ts in strikes:
        if 0 <= t - ts < 0.22:
            out.append(f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{0.35*(1-(t-ts)/0.22):.2f}"/>')
            out.append(f'<path d="M{bx+160},{top-220} L{bx+80},{top-480} L{bx+190},{top-500} L{bx+90},{top-760} L{bx+230},{top-560} L{bx+130},{top-540} L{bx+260},0" '
                       f'stroke="#FFF6B0" stroke-width="16" fill="none" stroke-linejoin="round"/>')
    t20 = pre_t(6)
    if t > t20:
        n = min(20, int(5 + (t - t20) * 18))
        out.append(pill(540, 1420, f"{n} RAYOS AL AÑO", back_out((t - t20) / 0.3), size=48))
    t_f = pre_t(4)
    if t_f <= t < t20:
        out.append(pill(540, 330, "FALSO", back_out((t - t_f) / 0.25), fill=RED, fg=WHITE, stroke=RED, size=60))
    return "".join(out)

def pre_pulpo(t):
    """Pulpo con tres corazones; al nadar, uno se para."""
    out = [grid_bg(t)]
    for k in range(18):
        bx = (k * 173) % 1000 + 40
        by = 980 - ((t * 90 + k * 61) % 900)
        out.append(f'<circle cx="{bx}" cy="{by:.1f}" r="{6+k%4*3}" fill="none" stroke="#7CC3F2" stroke-width="3" opacity="0.5"/>')
    s = back_out(t / 0.5)
    cx, cy = 540, 560 + 25 * math.sin(t * 2.2)
    out.append(f'<g transform="translate({cx} {cy:.1f}) scale({s:.3f}) translate({-cx} {-cy:.1f})">')
    for k in range(8):
        ang = math.radians(200 + k * (140 / 7))
        x0, y0 = cx + 150 * math.cos(ang) * 0.9, cy + 120
        wob = 40 * math.sin(t * 4 + k)
        x1, y1 = x0 + (k - 3.5) * 40 + wob, y0 + 200
        x2, y2 = x0 + (k - 3.5) * 70 - wob, y0 + 380
        out.append(f'<path d="M{x0:.1f},{y0:.1f} C{x1:.1f},{y1:.1f} {x2:.1f},{y2-120:.1f} {x2:.1f},{y2:.1f}" stroke="#B05FB8" stroke-width="{46-k%2*6}" fill="none" stroke-linecap="round"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="230" ry="210" fill="#B05FB8"/>')
    out.append(f'<ellipse cx="{cx-70}" cy="{cy-90}" rx="50" ry="70" fill="#C77FCE" opacity="0.6"/>')
    for ex in (-80, 80):
        out.append(f'<circle cx="{cx+ex}" cy="{cy+40}" r="42" fill="{WHITE}"/><circle cx="{cx+ex+8}" cy="{cy+46}" r="20" fill="{NAVY}"/>')
    out.append(f'<path d="M{cx-40},{cy+120} Q{cx},{cy+150} {cx+40},{cy+120}" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    out.append('</g>')
    # tres corazones
    t_h = pre_t(2)
    t_stop = pre_t(4)
    pos = [(250, 1250), (540, 1250), (830, 1250)]
    for k, (hx, hy) in enumerate(pos):
        t0 = t_h + k * 0.18
        if t < t0: continue
        stopped = k == 1 and t > t_stop
        beat = 1.0 if stopped else 1 + 0.12 * max(0, math.sin(t * 9 + k))
        col = "#6B7487" if stopped else RED
        out.append(heart(hx, hy, 1.6 * back_out((t - t0) / 0.3) * beat, col))
        if stopped:
            out.append(pill(hx, 1420, "PAUSA", back_out((t - t_stop) / 0.3), fill="#6B7487", fg=WHITE, stroke="#6B7487", size=40))
    if t > t_h:
        out.append(pill(540, 180, "3 CORAZONES", back_out((t - t_h) / 0.3), size=56))
    t_sigue = pre_t(5)
    if t > t_sigue:
        out.append(pill(540, 1730, "¡Y SIGUE!", back_out((t - t_sigue) / 0.3), fill=GREEN, fg=WHITE, stroke=GREEN, size=52))
    return "".join(out)

def phone(cx, cy, body, s=1.0, w=560, h=1000):
    """Móvil realista con pantalla blanca; body se dibuja en coordenadas de pantalla (0,0 arriba-izq)."""
    x0, y0 = cx - w / 2, cy - h / 2
    return (f'<g transform="translate({cx} {cy}) scale({s:.3f}) translate({-cx} {-cy})">'
            f'<rect x="{x0-22}" y="{y0-22}" width="{w+44}" height="{h+44}" rx="70" fill="#1B1F2A"/>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="52" fill="#F5F7FB"/>'
            f'<rect x="{cx-70}" y="{y0+14}" width="140" height="30" rx="15" fill="#1B1F2A"/>'
            f'<g transform="translate({x0} {y0})">{body}</g></g>')

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]

def pre_alquiler(t):
    """Gancho real: app del banco con el alquiler saliendo mes tras mes; el total sube hasta 48.000 €."""
    out = [grid_bg(t)]
    t_rep = pre_t(2)              # "y el siguiente"
    t_5 = pre_t(4)                # "en cinco años"
    t_48 = pre_t(5)               # "48.000 €"
    if t < t_rep:
        n = 1
    elif t < t_5:
        n = 1 + int((t - t_rep) / 0.45) + 1
    else:
        n = 60 if t >= t_48 else min(59, 4 + int((t - t_5) * 30))
    total = 800 * n if t < t_48 else 48000
    body = [f'<rect x="0" y="60" width="560" height="170" fill="{GREEN}"/>',
            f'<text x="36" y="118" font-family="Poppins" font-weight="500" font-size="28" fill="#FFFFFF">Mi cuenta · Movimientos</text>',
            f'<text x="36" y="200" font-family="Poppins" font-weight="700" font-size="64" fill="#FFFFFF">-{total:,.0f} €</text>'.replace(",", "."),
            f'<text x="380" y="200" font-family="Poppins" font-weight="500" font-size="24" fill="#E8F7E8">en alquiler</text>']
    rows = min(n, 7)
    for k in range(rows):
        m = n - 1 - k
        y = 290 + k * 96
        mes = f"{MESES[m % 12]} {2021 + m // 12}"
        body.append(f'<rect x="24" y="{y-52}" width="512" height="84" rx="18" fill="#FFFFFF"/>'
                    f'<circle cx="74" cy="{y-10}" r="26" fill="#FBE3E2"/>'
                    f'<path d="M62,{y-4} L74,{y-20} L86,{y-4} M66,{y-4} L66,{y+6} L82,{y+6} L82,{y-4}" stroke="{RED}" stroke-width="4" fill="none"/>'
                    f'<text x="118" y="{y-14}" font-family="Poppins" font-weight="600" font-size="28" fill="{NAVY}">Alquiler piso</text>'
                    f'<text x="118" y="{y+18}" font-family="Poppins" font-weight="400" font-size="22" fill="#6B7487">{mes}</text>'
                    f'<text x="516" y="{y}" font-family="Poppins" font-weight="700" font-size="30" fill="{RED}" text-anchor="end">-800,00 €</text>')
    out.append(phone(540, 760, "".join(body), back_out(t / 0.45)))
    if t >= t_5:
        out.append(pill(540, 1395, f"{min(60, n)} MESES", back_out((t - t_5) / 0.3), size=46))
    t_no = pre_t(6)
    if t >= t_no:
        out.append(pill(540, 170, "QUE NO VUELVEN", back_out((t - t_no) / 0.3), fill=RED, fg=WHITE, stroke=RED, size=54))
    return "".join(out)

def hook_casa(t):
    """Las monedas del alquiler entran en una casa que se va llenando: ¿y si fuera tuya?"""
    out = [grid_bg(t)]
    cx, by = 540, 1200
    s = back_out(t / 0.45)
    fill = min(1.0, max(0.0, (t - 0.4) / 2.2))
    top, bot = 640, by
    lvl = bot - (bot - top) * fill
    out.append(f'<g transform="translate({cx} {by}) scale({s:.3f}) translate({-cx} {-by})">'
               f'<clipPath id="casa"><path d="M{cx-260},{by} L{cx-260},{by-360} L{cx},{by-560} L{cx+260},{by-360} L{cx+260},{by} Z"/></clipPath>'
               f'<path d="M{cx-260},{by} L{cx-260},{by-360} L{cx},{by-560} L{cx+260},{by-360} L{cx+260},{by} Z" fill="#1E3560"/>'
               f'<rect clip-path="url(#casa)" x="{cx-270}" y="{lvl:.1f}" width="540" height="{by-lvl+5:.1f}" fill="{GREEN}"/>'
               f'<path d="M{cx-300},{by-330} L{cx},{by-600} L{cx+300},{by-330}" stroke="#E9EDF5" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               f'<path d="M{cx-260},{by} L{cx-260},{by-360} M{cx+260},{by-360} L{cx+260},{by} L{cx-260},{by}" stroke="#E9EDF5" stroke-width="16" fill="none"/>'
               f'<rect x="{cx-60}" y="{by-170}" width="120" height="170" rx="10" fill="#E9EDF5"/>'
               f'<circle cx="{cx+35}" cy="{by-85}" r="9" fill="{NAVY}"/></g>')
    if t > 0.3:
        for k in range(5):
            ph = ((t * 1.1) + k / 5) % 1
            x = 90 + (cx - 120 - 90) * ph
            out.append(coin(x, 860 - 90 * math.sin(ph * math.pi)))
        out.append(pill(180, 700, "800 €/MES", 1, size=38))
    t_tuya = chunk_t("h1", 2)
    if t >= t_tuya:
        out.append(pill(540, 1380, "TU CASA", back_out((t - t_tuya) / 0.3), fill=GREEN, fg=WHITE, stroke=GREEN, size=60))
    return "".join(out)

PRE_HOOKS = {"tiburon": pre_tiburon, "cohete": pre_cohete, "rayo": pre_rayo, "pulpo": pre_pulpo,
             "alquiler": pre_alquiler}
HOOKS = {"globo": hook_globo, "monedas": hook_monedas, "crono": hook_crono, "sello": hook_sello,
         "casa": hook_casa}

# ---------- profesor ----------
def fit_font(txt):
    size = 62
    while size > 44 and ImageFont.truetype(FONT_FILE, size).getlength(txt) > BOARD_MAXW:
        size -= 2
    return size
LINES = []
for k, (sid, txt, color, und) in enumerate(R.BOARD):
    s = SEG[sid]; size = fit_font(txt)
    w = ImageFont.truetype(FONT_FILE, size).getlength(txt) * 1.02
    LINES.append(dict(txt=txt, color=color, und=und, size=size, y=BOARD_Y0 + k * BOARD_STEP,
                      t0=s["t0"] + 0.1, t1=max(s["t1"] - 0.1, s["t0"] + 1.0), w=w))
REST = (459, 428)

def hand_at(t):
    prev = REST
    for ln in LINES:
        start = (BOARD_X + 6, ln["y"] - 20)
        if t < ln["t0"] - 0.25: return prev
        if t < ln["t0"]:
            p = ease((t - (ln["t0"] - 0.25)) / 0.25)
            return (prev[0] + (start[0] - prev[0]) * p, prev[1] + (start[1] - prev[1]) * p)
        if t < ln["t1"]:
            p = (t - ln["t0"]) / (ln["t1"] - ln["t0"])
            return (BOARD_X + p * ln["w"], ln["y"] - 20 + 6 * math.sin(t * 38))
        prev = (BOARD_X + ln["w"], ln["y"] - 20)
    return prev

def board_content(t):
    out = []
    for i, ln in enumerate(LINES):
        if t < ln["t0"]: continue
        p = min(1.0, (t - ln["t0"]) / (ln["t1"] - ln["t0"]))
        out.append(f'<clipPath id="c{i}"><rect x="{BOARD_X-10}" y="{ln["y"]-80}" width="{p*ln["w"]+14:.1f}" height="110"/></clipPath>')
        out.append(f'<text clip-path="url(#c{i})" x="{BOARD_X}" y="{ln["y"]}" font-family="Comic Relief" font-size="{ln["size"]}" '
                   f'font-style="italic" fill="{P.INK[ln["color"]]}">{esc(ln["txt"])}</text>')
        if ln["und"] and t > ln["t1"]:
            q = min(1.0, (t - ln["t1"]) / 0.4)
            out.append(f'<path d="M{BOARD_X-4},{ln["y"]+20} L{BOARD_X + q*ln["w"]:.1f},{ln["y"]+14}" stroke="{P.INK["verde"]}" stroke-width="7" stroke-linecap="round"/>')
    return "".join(out)

def profe_svg(t, f):
    talking = RMS[min(f, len(RMS) - 1)] > THR and (f // 3) % 2 == 0
    return P._fondo() + P._logo() + P._pizarra() + board_content(t) + P._profesor(hand_at(t), talking)

# ---------- cierre ----------
def cierre_svg(t):
    local = t - T_CIERRE
    t_btn = next(c["t0"] for c in first_cierre["chunks"] if "ESCR" in c["txt"])
    out = [P._fondo()]
    s = back_out(local / 0.5)
    out.append(f'<g transform="translate(540 330) scale({1.6*s:.3f}) translate(-540 -150)">{P._logo()}</g>')
    a1 = ease((local - 0.2) / 0.4)
    out.append(f'<g opacity="{a1:.2f}">'
               f'<text x="540" y="770" font-family="Poppins" font-weight="700" font-size="74" text-anchor="middle" xml:space="preserve">{marked(R.CIERRE["l1"], NAVY, GREEN)}</text>'
               f'<text x="540" y="870" font-family="Poppins" font-weight="700" font-size="74" text-anchor="middle" xml:space="preserve">{marked(R.CIERRE["l2"], NAVY, GREEN)}</text>'
               f'<text x="540" y="960" font-family="Poppins" font-weight="500" font-size="44" fill="{NAVY}" text-anchor="middle">{esc(R.CIERRE["sub"])}</text></g>')
    if t >= t_btn - 0.1:
        b = back_out((t - t_btn + 0.1) / 0.35)
        out.append(f'<g transform="translate(540 1140) scale({b:.3f}) translate(-540 -1140)">'
                   f'<rect x="200" y="1075" width="680" height="130" rx="65" fill="{GREEN}"/>'
                   f'<text x="540" y="1160" font-family="Poppins" font-weight="700" font-size="54" fill="{WHITE}" text-anchor="middle">Escríbeme ESTUDIO</text></g>'
                   f'<text x="540" y="1300" font-family="Poppins" font-weight="500" font-size="40" fill="{NAVY}" text-anchor="middle" opacity="{b:.2f}">por privado · @pulsocapital__</text>')
    out.append(f'<text x="540" y="1405" font-family="Poppins" font-size="26" fill="#6B7487" text-anchor="middle">Contenido educativo. No es asesoramiento financiero.</text>')
    return "".join(out)

def frame_svg(f):
    t = f / FPS; body = ""
    pre = getattr(R, "PRE_HOOK", None) and OFFSET > 0
    if pre and t < OFFSET:
        body += PRE_HOOKS[R.PRE_HOOK](t)
    elif t < T_PROFE + FADE:
        body += HOOKS[R.HOOK](t - OFFSET)
    if pre and abs(t - OFFSET) < 0.18:
        body += f'<rect width="1080" height="1920" fill="#FFFFFF" opacity="{(1-abs(t-OFFSET)/0.18)*0.9:.2f}"/>'
    if T_PROFE <= t < T_CIERRE + FADE:
        op = ease((t - T_PROFE) / FADE) if t < T_PROFE + FADE else 1
        body += f'<g opacity="{op:.3f}">{profe_svg(t, f)}</g>'
    if t >= T_CIERRE:
        body += f'<g opacity="{ease((t - T_CIERRE) / FADE):.3f}">{cierre_svg(t)}</g>'
    body += subtitle_svg(t)
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920">' + P._defs() + body + '</svg>'

def render(f):
    path = f"{REEL}/frames/f{f:05d}.png"
    if not os.path.exists(path):
        subprocess.run(["rsvg-convert", "-o", path], input=frame_svg(f).encode(), check=True)

if __name__ == "__main__":
    os.makedirs(f"{REEL}/frames", exist_ok=True)
    if len(sys.argv) > 2:
        for ts in sys.argv[2:]:
            subprocess.run(["rsvg-convert", "-o", f"{REEL}/prev_{ts}.png"], input=frame_svg(int(float(ts) * FPS)).encode(), check=True)
        sys.exit()
    n = int(math.ceil(TOTAL * FPS))
    with Pool(os.cpu_count() or 2) as pool:
        pool.map(render, range(n), chunksize=20)
    out = f"{REEL}/{os.path.basename(REEL)}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", f"{REEL}/frames/f%05d.png",
                    "-i", f"{REEL}/audio/voz_completa.wav", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest",
                    "-movflags", "+faststart", out], check=True)
    print("ok", out, n)
