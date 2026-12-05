"""Historia 07/12/2026 · ¿Te han dicho que NO a la hipoteca?"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from piezas import *

D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
b = fondo(W, H) + logo(540, 300, 1.05)
b += '<g transform="translate(0 -120)">'
b += lines(540, 640, ["¿Tu banco te ha", "dicho que *NO*", "a la hipoteca?"], 90, 1.18)
b += box(140, 1000, 800, 330, "#FFFFFF", 36, GREEN)
b += lines(540, 1085, ["No siempre es el final.", "Otro *banco*, otro *importe*", "u otro *plazo* pueden", "cambiar la respuesta."], 46, 1.4, weight=600)
b += lines(540, 1500, ["Lo miramos *contigo*"], 66)
b += box(190, 1560, 700, 130, GREEN, 65) + text(540, 1645, "Escríbeme ESTUDIO", 56, 700, color="#FFFFFF")
b += text(540, 1745, "Gratis y sin compromiso · @pulsocapital__", 34, 500)
b += "</g>"
print(render(svg(W, H, b), f"{D}/historia.png"))
