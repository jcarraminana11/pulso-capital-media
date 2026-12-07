"""Carrusel 14/12/2026 · Mitos y realidades de la hipoteca."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 6
out = [portada(N, ["*Mitos* de la", "hipoteca que", "te cuestan *dinero*"], "Y lo que pasa de verdad")]

def mito(pag, m, r, nota):
    b = cabecera("Mito vs. realidad")
    b += box(110, 520, 860, 260, "#FBE3E2", 30) + text(160, 590, "MITO", 36, 700, "start", RED)
    b += lines(540, 670, m, 50, 1.25, color=NAVY)
    b += box(110, 820, 860, 300, "#E3F5E1", 30) + text(160, 890, "REALIDAD", 36, 700, "start", GREEN)
    b += lines(540, 970, r, 46, 1.3, weight=600)
    b += text(540, 1200, nota, 28, 500, color=GREY)
    return svg(W, H, b + page_num(pag, N))

out.append(mito(2, ["“Con el 20 % ahorrado", "ya puedo comprar”"], ["Necesitas *≈ 30 %*:", "20 % de entrada + ~10 % de gastos"], "En Aragón, piso usado: ITP del 8 %."))
out.append(mito(3, ["“Me prestan sobre", "lo que pago”"], ["Normalmente, sobre la *tasación*.", "Si tasan menos, *pones tú* más"], "Por eso conviene saber la tasación pronto."))
out.append(mito(4, ["“Si mi banco dice que no,", "no hay nada que hacer”"], ["Cada banco tiene *sus criterios*.", "Otro banco puede decir que *sí*"], "Importe, plazo o titulares también cuentan."))
out.append(mito(5, ["“Las arras me", "aseguran el piso”"], ["Si luego no hay hipoteca,", "puedes *perder la señal*"], "Primero hipoteca, después arras."))
out.append(cierre(N, "¿Cuál te *creías*?", "Te lo aclaramos *gratis*"))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
