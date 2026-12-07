"""Historia 11/12/2026 · ¿Eres autónomo? También puedes tener hipoteca."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 640, ["¿Eres *autónomo*", "y quieres comprar?"], 84, 1.2)
b += box(140, 820, 800, 420, "#FFFFFF", 36, GREEN)
b += lines(540, 905, ["El banco mira tus", "*declaraciones* y tu *historial*.", "Bien preparado,", "tu expediente *suma*."], 46, 1.4, weight=600)
b += lines(540, 1330, ["Te ayudamos a *prepararlo*"], 56)
b += boton_estudio(1400) + text(540, 1600, "Gratis y sin compromiso · @pulsocapital__", 34, 500)
print(render(historia(b), f"{D}/historia.png"))
