"""Carrusel 12/12/2026 · Hipoteca de 150.000 €: 25 o 30 años, ¿cuánto pagas de intereses?
Ejemplo: 2,55 % TIN fijo. 25 años: 676,71 €/mes, intereses 53.013 €. 30 años: 596,59 €/mes, intereses 64.772 €."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 6
out = [portada(N, ["*150.000 €* a 25 o", "a 30 años:", "¿cuánto *pagas*?"], "Intereses con números")]

def plazo(pag, anos, cuota, intereses, total):
    b = cabecera(f"A {anos} años")
    b += text(540, 600, "Cuota al mes", 44, 500) + text(540, 720, cuota, 110, 700, color=GREEN)
    b += box(110, 820, 860, 130, "#FFFFFF", 24, "#C9D3E6") + text(150, 905, "Intereses", 46, 600, "start") + text(930, 905, intereses, 54, 700, "end", RED)
    b += box(110, 980, 860, 130, "#FFFFFF", 24, "#C9D3E6") + text(150, 1065, "Pagas en total", 46, 600, "start") + text(930, 1065, total, 54, 700, "end")
    b += text(540, 1200, "Ejemplo: 2,55 % TIN fijo, sin vinculaciones.", 30, 500, color=GREY)
    return svg(W, H, b + page_num(pag, N))

out.append(plazo(2, 25, "677 €", "≈ 53.000 €", "≈ 203.000 €"))
out.append(plazo(3, 30, "597 €", "≈ 64.800 €", "≈ 214.800 €"))

b = cabecera("La diferencia")
b += lines(540, 640, ["A 30 años pagas", "*80 € menos* al mes..."], 70)
b += lines(540, 880, ["...pero *≈ 11.800 €* más", "de intereses"], 70, color=NAVY, hl=RED)
out.append(svg(W, H, b + page_num(4, N)))

b = cabecera("El truco")
b += lines(540, 620, ["Pide el plazo largo", "si te da *tranquilidad*", "y amortiza cuando puedas"], 62)
b += box(140, 930, 800, 170, "#FFFFFF", 30, GREEN)
b += lines(540, 1005, ["En fija, la comisión es", "de *hasta el 2 %* (10 primeros años)"], 42, 1.35, weight=600)
out.append(svg(W, H, b + page_num(5, N)))

out.append(cierre(N, "¿25 o *30 años*?", "Lo vemos *contigo*", nota="Comisión: Banco de España (hipotecas desde 2019)."))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
