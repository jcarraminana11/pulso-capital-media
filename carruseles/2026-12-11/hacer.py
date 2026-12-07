"""Carrusel 11/12/2026 · Obra nueva o segunda mano en Aragón: lo que pagas de impuestos (piso de 200.000 €).
Fuente: aragon.es (ITP 8 % hasta 400.000 €; AJD primera transmisión 1,5 %; IVA vivienda 10 %)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 6
out = [portada(N, ["¿Obra *nueva* o", "*segunda* mano?"], "Impuestos en Aragón · piso de 200.000 €")]

def impuesto(pag, titulo, filas, total):
    b = cabecera(titulo)
    for i, (a, v) in enumerate(filas):
        y = 620 + i * 150
        b += box(110, y - 85, 860, 120, "#FFFFFF", 24, "#C9D3E6") + text(150, y, a, 44, 600, "start") + text(930, y, v, 50, 700, "end")
    y = 620 + len(filas) * 150 + 40
    b += box(110, y - 85, 860, 130, NAVY, 24) + text(150, y + 5, "Total impuestos", 46, 700, "start", "#FFFFFF") + text(930, y + 5, total, 56, 700, "end", "#7EE07A")
    return svg(W, H, b + page_num(pag, N))

out.append(impuesto(2, "Segunda mano", [("ITP (8 %)", "16.000 €")], "16.000 €"))
out.append(impuesto(3, "Obra nueva", [("IVA (10 %)", "20.000 €"), ("AJD (1,5 %)", "3.000 €")], "23.000 €"))

b = cabecera("Cara a cara")
b += text(300, 650, "Segunda mano", 44, 600) + text(780, 650, "Obra nueva", 44, 600)
b += text(300, 780, "16.000 €", 84, 700) + text(780, 780, "23.000 €", 84, 700, color=RED)
b += box(140, 900, 800, 170, "#FFFFFF", 30, GREEN)
b += lines(540, 975, ["La obra nueva paga", "*7.000 € más* de impuestos"], 46, 1.35, weight=600)
out.append(svg(W, H, b + page_num(4, N)))

b = cabecera("Y además...")
for i, it in enumerate(["Notaría y registro", "Gestoría (si la usas)", "Tasación del banco", "*Suma ≈ 10 %* para gastos"]):
    y = 600 + i * 150
    b += check(170, y - 18, 1.25) + text(230, y, it, 50, 600, "start")
out.append(svg(W, H, b + page_num(5, N)))

out.append(cierre(N, "¿Nueva o *usada*?", "Te hacemos las *cuentas*", nota="Tipos generales de Aragón; puede haber bonificaciones."))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
