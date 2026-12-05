"""Historia 06/12/2026 · Caso real: fija al 2,55 % TIN solo con nómina."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from piezas import *

D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
b = fondo(W, H) + logo(540, 300, 1.05)
b += '<g transform="translate(0 -120)">'
b += box(330, 520, 420, 90, GREEN, 45) + text(540, 580, "CASO REAL", 46, 700, color="#FFFFFF")
b += lines(540, 730, ["Hipoteca *FIJA*", "al *2,55 %* TIN"], 96, 1.2)
items = ["240.000 € a 30 años", "Solo con la *nómina*", "Cliente con contrato fijo", "Cuota ≈ *955 €/mes*"]
for i, it in enumerate(items):
    y = 1010 + i * 105
    b += check(230, y - 16, 1.0) + text(285, y, it, 50, 600, "start")
b += lines(540, 1500, ["¿Quieres la *tuya*?"], 70)
b += box(190, 1560, 700, 130, GREEN, 65) + text(540, 1645, "Escríbeme ESTUDIO", 56, 700, color="#FFFFFF")
b += text(540, 1745, "Estudio gratis y sin compromiso · @pulsocapital__", 32, 500)
b += lines(540, 1810, ["Caso concreto de un cliente. Las condiciones dependen",
                       "de cada perfil y de la aprobación del banco."], 24, 1.35, weight=400, color=GREY)
b += "</g>"
print(render(svg(W, H, b), f"{D}/historia.png"))
