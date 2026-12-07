"""Historia 14/12/2026 · ¿Cuánto puedes pedir según tu sueldo? (cuota ≤ 35 %, ejemplo 2,55 % TIN fijo a 30 años)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
b = lines(540, 620, ["¿Cuánto te *presta*", "el banco con", "tu *sueldo*?"], 80, 1.2)
rows = [("Cobras", "Te prestan ≈"), ("1.500 €", "132.000 €"), ("2.000 €", "176.000 €"), ("2.500 €", "220.000 €")]
for i, (a, c) in enumerate(rows):
    y = 960 + i * 110
    if i:
        b += f'<rect x="150" y="{y-72}" width="780" height="96" rx="20" fill="{"#EEF2F8" if i % 2 else "#FFFFFF"}"/>'
    b += text(340, y, a, 46 if i else 38, 700 if i else 600) + text(740, y, c, 46 if i else 38, 700 if i else 600, color=GREEN if i else GREY)
b += text(540, 1395, "Cuota ≤ 35 % del sueldo neto · 2,55 % fijo a 30 años · orientativo", 26, 500, color=GREY)
b += boton_estudio(1440) + text(540, 1640, "y te digo tu cifra · gratis", 36, 500)
print(render(historia(b), f"{D}/historia.png"))
