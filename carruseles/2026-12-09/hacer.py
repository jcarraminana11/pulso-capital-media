"""Carrusel 09/12/2026 · Semáforo: ¿cómo te ve el banco?"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 5
out = [portada(N, ["¿Cómo te *ve*", "el banco?"], "El semáforo de tu hipoteca")]
AMBAR = "#E8A317"

def semaforo(pag, col, nombre, items):
    b = cabecera("El semáforo del banco")
    b += f'<circle cx="540" cy="590" r="95" fill="{col}"/>' + text(540, 760, nombre, 60, 700, color=col)
    for i, it in enumerate(items):
        y = 880 + i * 105
        b += f'<circle cx="150" cy="{y-16}" r="14" fill="{col}"/>' + text(190, y, it, 44, 600, "start")
    return svg(W, H, b + page_num(pag, N))

out.append(semaforo(2, GREEN, "VERDE: adelante", ["Contrato *indefinido*", "Cuota *≤ 30-35 %* de tu sueldo", "Ahorro *≈ 30 %* del precio", "Sin deudas ni impagos"]))
out.append(semaforo(3, AMBAR, "ÁMBAR: hay que trabajarlo", ["Temporal o poca antigüedad", "Autónomo con poco historial", "Ahorro justo para la entrada", "Otros préstamos abiertos"]))
out.append(semaforo(4, RED, "ROJO: hoy, difícil", ["Impagos o deudas sin pagar", "Cuota por encima del *35 %*", "Sin ahorro para los gastos", "Ingresos sin poder justificar"]))
out.append(cierre(N, "¿De qué color *eres*?", "Te lo decimos *gratis*", nota="Orientativo: cada banco tiene sus propios criterios."))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
