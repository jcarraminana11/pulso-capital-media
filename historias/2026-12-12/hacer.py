"""Historia 12/12/2026 · Pregunta: ¿compras casa en 2027?"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 660, ["¿Quieres comprar", "casa en *2027*?"], 92, 1.2)
b += box(170, 860, 740, 130, "#FFFFFF", 65, GREEN) + text(540, 945, "Sí, ¡este año!", 52, 700, color=GREEN)
b += box(170, 1030, 740, 130, "#FFFFFF", 65, "#C9D3E6") + text(540, 1115, "Todavía no lo sé", 52, 700)
b += lines(540, 1290, ["Sea cual sea tu respuesta,", "empieza por saber *tus números*"], 42, 1.35, weight=500)
b += boton_estudio(1400) + text(540, 1600, "Estudio gratis · @pulsocapital__", 36, 500)
print(render(historia(b), f"{D}/historia.png"))
