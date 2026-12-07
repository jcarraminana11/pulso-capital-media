"""Historia 09/12/2026 · Estudio gratuito en 3 pasos."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 640, ["Tu estudio", "*hipotecario gratis*"], 88, 1.2)
b += text(540, 820, "en 3 pasos", 52, 500)
for i, (n, t) in enumerate([("1", "Me escribes *ESTUDIO*"), ("2", "Vemos tus *números*"), ("3", "Te digo *cuánto puedes pedir*")]):
    y = 960 + i * 150
    b += f'<circle cx="215" cy="{y-18}" r="48" fill="{GREEN}"/>' + text(215, y + 2, n, 56, 700, color="#FFFFFF") + text(290, y, t, 46, 600, "start")
b += boton_estudio(1420) + text(540, 1620, "Sin compromiso · @pulsocapital__", 36, 500)
print(render(historia(b), f"{D}/historia.png"))
