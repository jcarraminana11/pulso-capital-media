"""Profesor Pulso: plantilla fija para los reels de Pulso Capital.

Lienzo vertical 1080x1920. El profesor, la pizarra, el logo y las ondas
son SIEMPRE iguales. Solo cambian: el gancho, el contenido de la pizarra
y los subtítulos.

Uso:
    from profesor_pulso import frame_svg
    svg = frame_svg(lineas=[("100.000 € en el banco", "navy")],
                    subtitulo=("MIL", "EUROS PARADOS"),
                    mano=(459, 428), boca_abierta=False)
"""

W, H = 1080, 1920

# Paleta (muestreada del reel original)
NAVY = "#112241"
GREEN = "#4DB748"
WHITE = "#FFFFFF"
SKIN = "#F3C69F"
SKIN_DARK = "#E2AE84"
HAIR = "#D9DCE7"
HAIR_SHADE = "#C3C7D4"
MUSTACHE = "#B3BDC2"
GLASSES = "#2E2218"
MOUTH = "#602A2E"
INK = {"navy": "#1B2440", "rojo": "#D9534F", "verde": "#3FA33C"}

FONT_UI = "Poppins"
FONT_BOARD = "Comic Relief"  # manuscrita disponible; se puede cambiar

# Geometría fija
BOARD = dict(x=52, y=240, w=980, h=845)
SHOULDER_L = (478, 1200)   # hombro del brazo que escribe
ELBOW_REST = (281, 834)    # codo por defecto
HEAD_C = (637, 998)


def _defs():
    return f"""
  <defs>
    <linearGradient id="boardGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#FBFBFD"/>
      <stop offset="1" stop-color="#ECEEF4"/>
    </linearGradient>
    <filter id="sombra" x="-10%" y="-10%" width="120%" height="140%">
      <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#000" flood-opacity="0.12"/>
    </filter>
  </defs>"""


def _fondo():
    return f"""
  <rect width="{W}" height="{H}" fill="{WHITE}"/>
  <!-- onda superior izquierda -->
  <path d="M0,0 H500 C320,40 120,190 0,420 Z" fill="{GREEN}"/>
  <path d="M0,0 H470 C300,30 110,170 0,385 Z" fill="{NAVY}"/>
  <!-- onda inferior derecha -->
  <path d="M{W},1500 C980,1700 860,1860 760,{H} H{W} Z" fill="{GREEN}"/>
  <path d="M{W},1540 C990,1730 880,1870 800,{H} H{W} Z" fill="{NAVY}"/>"""


def _logo():
    cx = W / 2
    return f"""
  <g id="logo">
    <text x="{cx-16}" y="146" font-family="{FONT_UI}" font-weight="500" font-size="128"
          fill="{NAVY}" text-anchor="middle">P</text>
    <text x="{cx+14}" y="176" font-family="{FONT_UI}" font-weight="500" font-size="92"
          fill="{NAVY}" text-anchor="middle">C</text>
    <rect x="{cx-48}" y="112" width="96" height="16" fill="{WHITE}"/>
    <polyline points="{cx-48},120 {cx-12},120 {cx-2},100 {cx+10},140 {cx+20},110 {cx+28},120 {cx+48},120"
          fill="none" stroke="{GREEN}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
    <text x="{cx}" y="210" font-family="{FONT_UI}" font-weight="500" font-size="29"
          letter-spacing="3" fill="{NAVY}" text-anchor="middle">PULSO CAPITAL</text>
    <rect x="{cx-60}" y="222" width="120" height="4" rx="2" fill="{GREEN}"/>
  </g>"""


def _pizarra():
    b = BOARD
    return f"""
  <g id="pizarra">
    <rect x="{b['x']+50}" y="{b['y']+b['h']-2}" width="{b['w']-100}" height="24" rx="5" fill="{NAVY}"/>
    <rect x="{b['x']}" y="{b['y']}" width="{b['w']}" height="{b['h']}" rx="12" fill="{NAVY}"/>
    <rect x="{b['x']+7}" y="{b['y']+7}" width="{b['w']-14}" height="{b['h']-14}" rx="8" fill="{GREEN}"/>
    <rect x="{b['x']+13}" y="{b['y']+13}" width="{b['w']-26}" height="{b['h']-26}" rx="5" fill="url(#boardGrad)"/>
  </g>"""


def _esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _contenido(lineas, subrayar_primera=False):
    """lineas: lista de (texto, color) o (texto, color, tamaño)."""
    out = ['  <g id="pizarra-contenido">']
    y = 345
    for i, ln in enumerate(lineas):
        texto, color = ln[0], ln[1]
        size = ln[2] if len(ln) > 2 else 68
        out.append(
            f'    <text x="125" y="{y}" font-family="{FONT_BOARD}" font-size="{size}" '
            f'font-style="italic" fill="{INK.get(color, color)}">{_esc(texto)}</text>')
        if i == 0 and subrayar_primera:
            out.append(f'    <path d="M120,{y+18} Q300,{y+8} 470,{y+16}" stroke="{INK["verde"]}" '
                       f'stroke-width="6" fill="none" stroke-linecap="round"/>')
        y += 128
    out.append('  </g>')
    return "\n".join(out)


def _profesor(mano=(459, 428), boca_abierta=False):
    hx, hy = HEAD_C
    sx, sy = SHOULDER_L
    mx, my = mano
    # el codo sigue a la mano para que el brazo se mueva con naturalidad al escribir
    ex, ey = (sx + mx) / 2 - 170, (sy + my) / 2 + 40
    boca = (f'<ellipse cx="{hx+4}" cy="{hy+92}" rx="26" ry="20" fill="{MOUTH}"/>'
            f'<ellipse cx="{hx+4}" cy="{hy+102}" rx="14" ry="7" fill="#C9575E"/>'
            if boca_abierta else
            f'<path d="M{hx-22},{hy+90} Q{hx+4},{hy+104} {hx+30},{hy+90}" stroke="{MOUTH}" '
            f'stroke-width="7" fill="none" stroke-linecap="round"/>')
    return f"""
  <g id="profesor">
    <!-- cuerpo / traje -->
    <path d="M440,{H} L450,1235 Q455,1165 540,1150 L740,1150 Q830,1165 845,1240 L880,1470 L860,{H} Z" fill="{NAVY}"/>
    <!-- camisa y corbata -->
    <path d="M580,1150 L640,1250 L700,1150 Z" fill="{WHITE}"/>
    <path d="M622,1165 L658,1165 L668,1300 L640,1345 L612,1300 Z" fill="{GREEN}"/>
    <path d="M622,1160 L658,1160 L652,1188 L628,1188 Z" fill="#3E9B3A"/>
    <!-- solapas -->
    <path d="M560,1152 L640,1290 L600,1150 Z" fill="#0B1830"/>
    <path d="M720,1152 L640,1290 L680,1150 Z" fill="#0B1830"/>
    <!-- brazo derecho (cuelga) con libro -->
    <path d="M815,1210 Q850,1360 790,1520" stroke="{NAVY}" stroke-width="74" fill="none" stroke-linecap="round"/>
    <g transform="rotate(-14 760 1575)">
      <rect x="690" y="1500" width="130" height="160" rx="10" fill="{GREEN}"/>
      <rect x="690" y="1500" width="20" height="160" rx="6" fill="#3A9A37"/>
    </g>
    <!-- cabeza -->
    <ellipse cx="{hx-118}" cy="{hy+10}" rx="34" ry="42" fill="{SKIN}"/>
    <ellipse cx="{hx+118}" cy="{hy+10}" rx="34" ry="42" fill="{SKIN}"/>
    <ellipse cx="{hx}" cy="{hy+20}" rx="112" ry="128" fill="{SKIN}"/>
    <rect x="{hx-40}" y="{hy+120}" width="80" height="40" fill="{SKIN_DARK}"/>
    <!-- pelo -->
    <path d="M{hx-140},{hy+10} C{hx-170},{hy-60} {hx-110},{hy-120} {hx-60},{hy-105}
             C{hx-30},{hy-140} {hx+40},{hy-140} {hx+70},{hy-105}
             C{hx+120},{hy-120} {hx+175},{hy-60} {hx+140},{hy+10}
             C{hx+120},{hy-40} {hx+90},{hy-60} {hx+60},{hy-62}
             C{hx+20},{hy-80} {hx-20},{hy-80} {hx-60},{hy-62}
             C{hx-90},{hy-60} {hx-120},{hy-40} {hx-140},{hy+10} Z" fill="{HAIR}"/>
    <path d="M{hx-150},{hy+25} C{hx-175},{hy-15} {hx-150},{hy-50} {hx-115},{hy-45} L{hx-110},{hy+40} Z" fill="{HAIR}"/>
    <path d="M{hx+150},{hy+25} C{hx+175},{hy-15} {hx+150},{hy-50} {hx+115},{hy-45} L{hx+110},{hy+40} Z" fill="{HAIR}"/>
    <!-- cejas -->
    <path d="M{hx-80},{hy-42} Q{hx-48},{hy-58} {hx-16},{hy-42}" stroke="{HAIR_SHADE}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <path d="M{hx+16},{hy-42} Q{hx+48},{hy-58} {hx+80},{hy-42}" stroke="{HAIR_SHADE}" stroke-width="10" fill="none" stroke-linecap="round"/>
    <!-- gafas y ojos -->
    <circle cx="{hx-46}" cy="{hy+2}" r="38" fill="{WHITE}" stroke="{GLASSES}" stroke-width="8"/>
    <circle cx="{hx+46}" cy="{hy+2}" r="38" fill="{WHITE}" stroke="{GLASSES}" stroke-width="8"/>
    <line x1="{hx-8}" y1="{hy}" x2="{hx+8}" y2="{hy}" stroke="{GLASSES}" stroke-width="7"/>
    <circle cx="{hx-42}" cy="{hy+4}" r="13" fill="{GLASSES}"/>
    <circle cx="{hx+50}" cy="{hy+4}" r="13" fill="{GLASSES}"/>
    <!-- nariz y bigote -->
    <path d="M{hx},{hy+18} Q{hx+14},{hy+44} {hx-2},{hy+52}" stroke="{SKIN_DARK}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <path d="M{hx-62},{hy+78} C{hx-40},{hy+44} {hx-10},{hy+52} {hx+2},{hy+62}
             C{hx+14},{hy+52} {hx+44},{hy+44} {hx+66},{hy+78}
             C{hx+40},{hy+70} {hx+20},{hy+76} {hx+2},{hy+74}
             C{hx-16},{hy+76} {hx-38},{hy+70} {hx-62},{hy+78} Z" fill="{MUSTACHE}"/>
    {boca}
    <!-- brazo que escribe -->
    <polyline points="{sx},{sy} {ex},{ey} {mx},{my}" stroke="{NAVY}" stroke-width="78" fill="none"
              stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="{mx}" cy="{my}" r="36" fill="{SKIN}"/>
    <g transform="rotate(-25 {mx} {my})">
      <rect x="{mx-9}" y="{my-70}" width="18" height="44" rx="4" fill="#2B2B2B"/>
      <rect x="{mx-6}" y="{my-82}" width="12" height="14" rx="3" fill="#555"/>
    </g>
  </g>"""


def _subtitulo(sub):
    """sub: lista de (palabra, resaltar) -> resaltadas en verde, resto azul marino."""
    if not sub:
        return ""
    n = sum(len(w) for w, _ in sub) + len(sub) - 1
    w = max(260, int(n * 36) + 80)
    x = (W - w) / 2
    y = 1505
    spans = " ".join(
        f'<tspan fill="{GREEN if r else NAVY}">{_esc(p)}</tspan>' for p, r in sub)
    return f"""
  <g id="subtitulo" filter="url(#sombra)">
    <rect x="{x}" y="{y}" width="{w}" height="92" rx="16" fill="{WHITE}"/>
    <rect x="{x+6}" y="{y+86}" width="{w-12}" height="7" rx="3" fill="{GREEN}"/>
    <text x="{W/2}" y="{y+64}" font-family="{FONT_UI}" font-weight="700" font-size="54"
          text-anchor="middle">{spans}</text>
  </g>"""


def frame_svg(lineas=(), subtitulo=None, mano=(459, 428), boca_abierta=False,
              subrayar_primera=False):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            + _defs() + _fondo() + _logo() + _pizarra()
            + _contenido(lineas, subrayar_primera) + _profesor(mano, boca_abierta)
            + _subtitulo(subtitulo) + "\n</svg>\n")
