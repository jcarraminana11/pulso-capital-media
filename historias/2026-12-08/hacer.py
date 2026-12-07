"""Historia 08/12/2026 · ¿Primera vivienda? Te acompañamos de principio a fin."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 640, ["¿Vas a comprar tu", "*primera vivienda*?"], 84, 1.2)
b += box(140, 820, 800, 470, "#FFFFFF", 36, GREEN)
for i, it in enumerate(["Vemos cuánto te *prestan*", "Comparamos *bancos*", "Te acompañamos *hasta la firma*"]):
    y = 925 + i * 135
    b += check(200, y - 14, 1.0) + text(250, y, it, 40, 600, "start")
b += boton_estudio(1400) + text(540, 1600, "Estudio gratis · @pulsocapital__", 36, 500)
print(render(historia(b), f"{D}/historia.png"))
