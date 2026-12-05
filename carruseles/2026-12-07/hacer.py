"""Carrusel 07/12/2026 · Los papeles que te pide el banco para la hipoteca (checklist para guardar)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from piezas import *

D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
N = 6
out = []

# 1 · portada
b = fondo(W, H) + logo(540, 300, 1.15)
b += lines(540, 580, ["¿Qué *papeles* te", "pide el banco para", "la *hipoteca*?"], 84)
b += text(540, 900, "Checklist para no dejarte nada", 44, 500)
b += box(300, 1040, 480, 96, GREEN, 48) + text(540, 1102, "Guárdalo  →", 44, 700, color="#FFFFFF")
b += page_num(1, N)
out.append(svg(W, H, b))

def lista(n, titulo, items, nota, pag):
    b = fondo(W, H) + logo(540, 200, 0.75)
    b += box(90, 330, 900, 120, NAVY, 30) + text(540, 410, f"{n} · {titulo}", 54, 700, color="#FFFFFF", hl="#7EE07A")
    for i, it in enumerate(items):
        y = 600 + i * 150
        b += check(170, y - 18, 1.25) + text(230, y, it, 50, 600, "start")
    if nota:
        b += text(540, 1180, nota, 32, 500, color=GREY)
    b += page_num(pag, N)
    return svg(W, H, b)

out.append(lista(1, "Quién eres", ["DNI o NIE de *cada* titular", "Capitulaciones (si las hay)"], "Si estás separado/a: convenio o sentencia", 2))
out.append(lista(2, "Lo que ganas", ["Las *3 últimas* nóminas", "Contrato de trabajo", "Vida laboral *reciente*"],
                 "Vida laboral: gratis en la Seguridad Social", 3))
out.append(lista(3, "Hacienda y cuentas", ["Última *declaración* de la renta", "Extractos del banco", "Recibos de otros préstamos"],
                 "El banco mira si tienes descubiertos o deudas", 4))
out.append(lista(4, "Si eres autónomo", ["Trimestrales de *IVA* e *IRPF*", "Última declaración de la renta", "Vida laboral"],
                 "Cada banco puede pedir algún papel más", 5))

# 6 · cierre
b = fondo(W, H) + logo(540, 330, 1.15)
b += lines(540, 620, ["¿Lo tienes *todo*?", "Te lo revisamos"], 76)
b += text(540, 820, "Estudio gratis de tu hipoteca en Zaragoza", 40, 500)
b += box(240, 900, 600, 120, GREEN, 60) + text(540, 980, "Escribe ESTUDIO", 54, 700, color="#FFFFFF")
b += text(540, 1090, "por privado · @pulsocapital__", 38, 500)
b += text(540, 1200, "Contenido educativo. No es asesoramiento financiero.", 26, 400, color=GREY)
b += page_num(6, N)
out.append(svg(W, H, b))

for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
