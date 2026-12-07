"""Plantillas comunes de carrusel e historia (semana 08-14/12/2026), mismo estilo que carruseles/2026-12-07."""
from piezas import *

W, H = 1080, 1350
SW, SH = 1080, 1920


def portada(n, titulo, sub, cta="Desliza  →"):
    b = fondo(W, H) + logo(540, 300, 1.15)
    b += lines(540, 600 - (len(titulo) - 3) * 45, titulo, 84)
    b += lines(540, 920, sub if isinstance(sub, list) else [sub], 44, weight=500)
    b += box(300, 1040, 480, 96, GREEN, 48) + text(540, 1102, cta, 44, 700, color="#FFFFFF")
    return svg(W, H, b + page_num(1, n))


def cabecera(titulo):
    return fondo(W, H) + logo(540, 200, 0.75) + box(90, 330, 900, 120, NAVY, 30) + text(540, 410, titulo, 54, 700, color="#FFFFFF", hl="#7EE07A")


def cierre(n, l1, l2, sub="Estudio gratis de tu hipoteca en Zaragoza", nota=None):
    b = fondo(W, H) + logo(540, 330, 1.15)
    b += lines(540, 620, [l1, l2], 76)
    b += text(540, 820, sub, 40, 500)
    b += box(240, 900, 600, 120, GREEN, 60) + text(540, 980, "Escribe ESTUDIO", 54, 700, color="#FFFFFF")
    b += text(540, 1090, "por privado · @pulsocapital__", 38, 500)
    if nota:
        b += text(540, 1160, nota, 26, 400, color=GREY)
    b += text(540, 1210, "Contenido educativo. No es asesoramiento financiero.", 26, 400, color=GREY)
    return svg(W, H, b + page_num(n, n))


def historia(cuerpo):
    """Historia 1080x1920 con ~250 px libres arriba y abajo."""
    return svg(SW, SH, fondo(SW, SH) + logo(540, 380, 1.0) + cuerpo)


def boton_estudio(y, txt="Escríbeme ESTUDIO"):
    return box(190, y, 700, 130, GREEN, 65) + text(540, y + 85, txt, 56, 700, color="#FFFFFF")
