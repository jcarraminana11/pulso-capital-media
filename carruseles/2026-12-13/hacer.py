"""Carrusel 13/12/2026 · Ir solo al banco vs. ir con bróker."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../pipeline"))
from plantillas_semana import *
D = os.path.dirname(os.path.abspath(__file__))
N = 5
out = [portada(N, ["¿Solo al *banco*", "o con *bróker*?"], "Lo que cambia")]

b = cabecera("Cara a cara")
b += text(420, 560, "Solo", 46, 700, color=GREY) + text(780, 560, "Con bróker", 46, 700, color=GREEN)
rows = [("Bancos", "1 (el tuyo)", "*Varios*"), ("Papeles", "Por tu cuenta", "*Te los preparamos*"),
        ("Negociar", "Tú solo", "*Lo hacemos contigo*"), ("Firma", "Tú solo", "*Te acompañamos*")]
for i, (a, c1, c2) in enumerate(rows):
    y = 690 + i * 135
    b += f'<rect x="70" y="{y-82}" width="940" height="115" rx="18" fill="{"#EEF2F8" if i % 2 == 0 else "#FFFFFF"}"/>'
    b += text(100, y, a, 36, 600, "start") + text(420, y, c1, 34, 500, color=GREY) + text(790, y, c2, 36, 700)
out.append(svg(W, H, b + page_num(2, N)))

b = cabecera("¿Cuándo te conviene?")
for i, it in enumerate(["Es tu *primera* vivienda", "Eres *autónomo*", "Tu banco ya te dijo que *no*", "Sin tiempo para ir banco a banco"]):
    y = 600 + i * 150
    b += check(170, y - 18, 1.25) + text(230, y, it, 44, 600, "start")
out.append(svg(W, H, b + page_num(3, N)))

b = cabecera("En Pulso Capital")
b += lines(540, 640, ["Estudiamos tu caso,", "buscamos la *mejor financiación*", "y te acompañamos", "*de principio a fin*"], 58)
b += text(540, 1120, "Tu hipoteca, en las mejores manos.", 44, 600, color=GREEN)
out.append(svg(W, H, b + page_num(4, N)))

out.append(cierre(N, "¿Empezamos?", "El estudio es *gratis*"))
for i, s in enumerate(out, 1):
    print(render(s, f"{D}/slide{i}.png"))
