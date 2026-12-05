"""Carrusel 06/12/2026 · ¿Cuánto tienes que ahorrar para un piso de 200.000 € en Zaragoza?"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from piezas import *

D = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
N = 6
out = []

# 1 · portada
b = fondo(W, H) + logo(540, 300, 1.15)
b += lines(540, 560, ["¿Cuánto tienes", "que *ahorrar* para", "un piso de", "*200.000 €*", "en Zaragoza?"], 82)
b += box(330, 1080, 420, 96, GREEN, 48) + text(540, 1142, "Desliza  →", 44, 700, color="#FFFFFF")
b += page_num(1, N)
out.append(svg(W, H, b))

def card(n, titulo, cuerpo, cifra, nota, pag):
    b = fondo(W, H) + logo(540, 200, 0.75)
    b += box(90, 330, 900, 120, NAVY, 30) + text(540, 410, f"{n} · {titulo}", 54, 700, color="#FFFFFF", hl="#7EE07A")
    b += lines(540, 560, cuerpo, 52, 1.3, weight=500)
    b += box(190, 860, 700, 210, "#FFFFFF", 36, GREEN) + text(540, 1000, cifra, 108, 700, color=GREEN)
    b += text(540, 1140, nota, 32, 500, color=GREY)
    b += page_num(pag, N)
    return svg(W, H, b)

# 2 · entrada
out.append(card(1, "La entrada",
                ["El banco suele financiar", "como máximo el *80 %*.", "El *20 %* lo pones tú."],
                "40.000 €", "20 % de 200.000 €", 2))
# 3 · impuesto
out.append(card(2, "El impuesto (ITP)",
                ["En Aragón, vivienda usada:", "*8 %* hasta 400.000 €."],
                "16.000 €", "8 % de 200.000 € · obra nueva tributa distinto", 3))
# 4 · resto de gastos
out.append(card(3, "Resto de gastos",
                ["Notaría, registro,", "gestoría y tasación."],
                "≈ 3.000 €", "Cifra aproximada: depende de cada operación", 4))

# 5 · total + cuota
b = fondo(W, H) + logo(540, 200, 0.75)
b += text(540, 400, "Total que necesitas *ahorrar*", 56)
rows = [("Entrada (20 %)", "40.000 €"), ("ITP (8 %)", "16.000 €"), ("Otros gastos", "≈ 3.000 €")]
for i, (k, v) in enumerate(rows):
    y = 500 + i * 100
    b += text(150, y, k, 46, 500, "start") + text(930, y, v, 46, 700, "end")
    b += f'<line x1="150" y1="{y+32}" x2="930" y2="{y+32}" stroke="#D5DBE6" stroke-width="3"/>'
b += box(120, 800, 840, 130, NAVY, 30)
b += text(170, 885, "TOTAL", 52, 700, "start", "#FFFFFF") + text(910, 885, "≈ 59.000 €", 62, 700, "end", "#7EE07A")
b += text(540, 1000, "Casi un *30 %* del precio del piso", 42, 600)
b += lines(540, 1090, ["Hipoteca de 160.000 € a 30 años (fija al 2,55 % TIN):",
                       "cuota ≈ *636 €/mes* → necesitas cobrar ≈ *1.820 € netos*"], 30, 1.45, weight=500)
b += page_num(5, N)
out.append(svg(W, H, b))

# 6 · cierre
b = fondo(W, H) + logo(540, 330, 1.15)
b += lines(540, 620, ["¿Quieres *tus* números", "exactos?"], 76)
b += text(540, 820, "Te hacemos el estudio gratis en Zaragoza", 40, 500)
b += box(240, 900, 600, 120, GREEN, 60) + text(540, 980, "Escribe ESTUDIO", 54, 700, color="#FFFFFF")
b += text(540, 1090, "por privado · @pulsocapital__", 38, 500)
b += text(540, 1200, "Contenido educativo. No es asesoramiento financiero.", 26, 400, color=GREY)
b += page_num(6, N)
out.append(svg(W, H, b))

for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
