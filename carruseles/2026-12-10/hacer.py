"""Carrusel 10/12/2026 · Solo o en pareja: ¿cuánto te presta el banco?
Cálculo: cuota máx. 35 % del sueldo neto; ejemplo al 2,55 % TIN fijo a 30 años (3,977 € de cuota por cada 1.000 €)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 5
out = [portada(N, ["¿Solo o en *pareja*?", "Lo que te presta", "el *banco*"], "Ejemplo con números")]

b = cabecera("La regla del banco")
b += lines(540, 640, ["Tu cuota no debería", "pasar del *35 %*", "de lo que cobras *neto*"], 66)
b += box(140, 920, 800, 200, "#FFFFFF", 30, GREEN)
b += lines(540, 1005, ["1.500 € netos → cuota *525 €*", "3.000 € netos → cuota *1.050 €*"], 46, 1.4, weight=600)
out.append(svg(W, H, b + page_num(2, N)))

b = cabecera("Solo vs. pareja")
rows = [("", "Solo", "Pareja"), ("Sueldo neto", "1.500 €", "3.000 €"), ("Cuota máx.", "525 €", "1.050 €"),
        ("Préstamo", "≈ 132.000 €", "≈ 264.000 €"), ("Piso (80 %)", "≈ 165.000 €", "≈ 330.000 €")]
for i, (a, c1, c2) in enumerate(rows):
    y = 580 + i * 125
    if i:
        b += f'<rect x="90" y="{y-80}" width="900" height="110" rx="18" fill="{"#EEF2F8" if i % 2 else "#FFFFFF"}"/>'
    w = 700 if i == 0 else 600
    b += text(115, y, a, 38, 600, "start") + text(530, y, c1, 40, w) + text(820, y, c2, 40, w, color=GREEN if i else NAVY)
b += text(540, 1200, "Ejemplo al 2,55 % TIN fijo a 30 años. Orientativo.", 30, 500, color=GREY)
out.append(svg(W, H, b + page_num(3, N)))

b = cabecera("Ojo en pareja")
for i, it in enumerate(["Los dos firmáis *toda* la deuda", "El banco mira las *deudas* de los dos", "Necesitáis también el *30 %* ahorrado"]):
    y = 620 + i * 170
    b += check(150, y - 14, 1.1) + text(200, y, it, 40, 600, "start")
out.append(svg(W, H, b + page_num(4, N)))

out.append(cierre(N, "¿Cuánto os *prestan*?", "Lo calculamos *gratis*"))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
