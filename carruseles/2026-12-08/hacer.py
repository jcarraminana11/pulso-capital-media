"""Carrusel 08/12/2026 · De ver el piso a tener las llaves: los 6 pasos."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 6
out = [portada(N, ["De ver el *piso*", "a tener las", "*llaves*"], "Los 6 pasos, en orden")]

def pasos(pag, items):
    b = cabecera("Paso a paso")
    for i, (num, tit, desc) in enumerate(items):
        y = 560 + i * 330
        b += f'<circle cx="170" cy="{y}" r="62" fill="{GREEN}"/>' + text(170, y + 26, str(num), 72, 700, color="#FFFFFF")
        b += text(270, y - 10, tit, 56, 700, "start")
        b += lines(270, y + 60, desc, 38, 1.3, weight=500, anchor="start")
        if i == 0:
            b += f'<line x1="170" y1="{y+70}" x2="170" y2="{y+260}" stroke="{GREEN}" stroke-width="8" stroke-dasharray="16 14"/>'
    return svg(W, H, b + page_num(pag, N))

out.append(pasos(2, [(1, "Estudio", ["Saber *cuánto te prestan*", "antes de buscar piso"]),
                     (2, "Arras", ["La señal al vendedor.", "Mejor con la hipoteca *preaprobada*"])]))
out.append(pasos(3, [(3, "Tasación", ["El banco presta sobre", "el *valor de tasación*"]),
                     (4, "FEIN", ["La oferta vinculante", "del banco, por escrito"])]))
out.append(pasos(4, [(5, "10 días", ["Mínimo entre la FEIN y la firma,", "con *visita gratis al notario*"]),
                     (6, "Firma", ["Escritura e hipoteca", "en la notaría: *¡llaves!*"])]))

b = cabecera("El error más caro")
b += lines(540, 640, ["Firmar arras", "*sin saber* si el banco", "te va a dar la hipoteca"], 64)
b += box(110, 900, 860, 200, "#FFFFFF", 30, GREEN)
b += lines(540, 985, ["Si te echas atrás,", "*puedes perder la señal*"], 46, 1.35, weight=600)
b += text(540, 1200, "Arras penitenciales · art. 1454 del Código Civil", 30, 500, color=GREY)
out.append(svg(W, H, b + page_num(5, N)))

out.append(cierre(N, "¿Empiezas por el *paso 1*?", "Te hacemos el *estudio*", nota="Plazo de 10 días: Ley 5/2019 de crédito inmobiliario."))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
