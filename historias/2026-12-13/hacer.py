"""Historia 13/12/2026 · Lo que hacemos por ti."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 640, ["Tú buscas *casa*.", "Nosotros, la *hipoteca*."], 80, 1.25)
b += box(140, 800, 800, 470, "#FFFFFF", 36, GREEN)
for i, it in enumerate(["Estudiamos *tu caso*", "Comparamos *varios bancos*", "Preparamos *tus papeles*"]):
    y = 905 + i * 135
    b += check(200, y - 14, 1.0) + text(250, y, it, 42, 600, "start")
b += boton_estudio(1400) + text(540, 1600, "Tu hipoteca, en las mejores manos", 36, 500)
print(render(historia(b), f"{D}/historia.png"))
