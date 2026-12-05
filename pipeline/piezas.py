"""Generador de carruseles (1080x1350) e historias (1080x1920) de Pulso Capital.

Mismo fondo (blanco con ondas azul y verde), mismo logo y mismos colores siempre.
Uso como módulo: from piezas import slide, story, render
"""
import os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import profesor_pulso as P

NAVY = "#102239"      # texto principal y cajas
GREEN = "#06A606"     # acentos
WAVE_B = "#0B3155"
WAVE_G = "#38BC4B"
GREY = "#6B7487"
RED = "#D9534F"
F = "Poppins"


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def marked(txt, base=NAVY, hl=GREEN):
    """*texto* en verde."""
    out = []
    for k, part in enumerate(txt.split("*")):
        if part:
            out.append(f'<tspan fill="{hl if k % 2 else base}">{esc(part)}</tspan>')
    return "".join(out)


def fondo(w, h):
    s = w / 1080
    return (f'<rect width="{w}" height="{h}" fill="#FDFDFD"/>'
            f'<path d="M0,0 H{430*s} C{280*s},{35*s} {100*s},{160*s} 0,{360*s} Z" fill="{WAVE_G}"/>'
            f'<path d="M0,0 H{400*s} C{260*s},{25*s} {90*s},{145*s} 0,{325*s} Z" fill="{WAVE_B}"/>'
            f'<path d="M{w},{h-330*s} C{w-90*s},{h-150*s} {w-210*s},{h-40*s} {w-330*s},{h} H{w} Z" fill="{WAVE_G}"/>'
            f'<path d="M{w},{h-295*s} C{w-80*s},{h-130*s} {w-190*s},{h-30*s} {w-295*s},{h} H{w} Z" fill="{WAVE_B}"/>')


def logo(cx, cy, scale=1.0):
    # logo oficial dibujado (mismo que el de los reels), centrado en (cx, cy)
    return f'<g transform="translate({cx} {cy}) scale({scale}) translate(-540 -165)">{P._logo()}</g>'


def text(x, y, txt, size, weight=700, anchor="middle", color=NAVY, hl=GREEN):
    return (f'<text x="{x}" y="{y}" font-family="{F}" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" xml:space="preserve">{marked(txt, color, hl)}</text>')


def lines(x, y, rows, size, gap=1.25, **kw):
    return "".join(text(x, y + i * size * gap, r, size, **kw) for i, r in enumerate(rows))


def box(x, y, w, h, fill=NAVY, r=26, stroke=None):
    st = f' stroke="{stroke}" stroke-width="5"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}"{st}/>'


def check(cx, cy, s=1.0, color=GREEN):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><circle r="26" fill="{color}"/>'
            f'<path d="M-12,1 L-3,10 L13,-9" stroke="#FFFFFF" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')


def page_num(i, n, w=1080, h=1350):
    return text(w - 70, h - 50, f"{i}/{n}", 28, 500, "end", GREY)


def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body}</svg>'


def render(svg_txt, out_png):
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    subprocess.run(["rsvg-convert", "-o", out_png], input=svg_txt.encode(), check=True)
    # JPG para Instagram (sin transparencias, menor peso)
    out_jpg = out_png[:-4] + ".jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out_png, "-q:v", "2", out_jpg], check=True)
    os.remove(out_png)
    return out_jpg
