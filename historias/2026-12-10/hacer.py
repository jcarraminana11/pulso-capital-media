"""Historia 10/12/2026 · Caso real: fija al 2,55 % TIN solo con nómina (dato autorizado por Jesús; solo TIN)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = box(330, 540, 420, 90, NAVY, 45) + text(540, 600, "CASO REAL", 46, 700, color="#FFFFFF")
b += lines(540, 760, ["Hipoteca fija al", "*2,55 % TIN*"], 92, 1.15)
b += text(540, 970, "solo con la nómina", 50, 600)
b += box(140, 1030, 800, 300, "#FFFFFF", 36, GREEN)
b += lines(540, 1110, ["240.000 € a 30 años", "Contrato fijo", "Cuota ≈ *955 €/mes*"], 50, 1.35, weight=600)
b += boton_estudio(1390) 
b += lines(540, 1600, ["Caso concreto de un cliente. Las condiciones dependen", "de cada perfil y de la aprobación del banco."], 26, 1.35, weight=500, color=GREY)
print(render(historia(b), f"{D}/historia.png"))
