# Registro de publicaciones (para no repetir temas)

| Fecha | Hora | Tipo | Tema | Carpeta |
|---|---|---|---|---|
| 02/12/2026 | — | Reel 1 | ¿Cuánto dinero necesitas? (cuentas al 80 %) | (anterior) |
| 03/12/2026 | — | Reel 2 | Rentabilidad real de un piso | (anterior) |
| 06/12/2026 | 10:00 | Carrusel | ¿Cuánto ahorrar para un piso de 200.000 € en Zaragoza? (entrada 20 %, ITP Aragón 8 %, gastos ≈ 3.000 €, total ≈ 59.000 €) | carruseles/2026-12-06 |
| 06/12/2026 | 16:00 | Historia | Caso real: fija 2,55 % TIN solo con nómina, 240.000 € a 30 años, cuota ≈ 955 € | historias/2026-12-06 |
| 06/12/2026 | 20:00 | Reel 5 | 3 errores que hacen que el banco te diga que no (pre-gancho pulpo, gancho sello DENEGADA) | reels/reel05 |

Descartados por el usuario: Reel 3 "El piso que se paga solo" (no le gusta). Reel 4 "Buena inversión en 10 s" está hecho pero sin publicar.
| 07/12/2026 | 10:00 | Carrusel | Papeles que pide el banco para la hipoteca (checklist: DNI, nóminas, contrato, vida laboral, renta, extractos, autónomos) | carruseles/2026-12-07 |
| 07/12/2026 | 16:00 | Historia | ¿Tu banco te ha dicho que NO? Otro banco, importe o plazo pueden cambiar la respuesta | historias/2026-12-07 |
| 07/12/2026 | 20:00 | Reel 6 | ¿Y si tu alquiler de 800 € pagara una casa tuya? (gancho real: app del banco con 60 meses de alquiler = 48.000 €; voz fluida en una toma) | reels/reel06 |

## Reglas de reels desde el 05/12/2026 (pedidas por el usuario)
- **Gancho real**: situaciones reales y cercanas del espectador (alquiler, nómina, el banco, una tasación…) con escenas realistas (móvil, app del banco, recibos), no curiosidades sin relación (nada de pulpos ni tiburones).
- **Diálogo fluido, sin parones**: todo el reel (pre-gancho incluido) en UNA sola toma con `pipeline/voz.py`; texto escrito como se habla, enlazando frases con comas y "y", sin puntos suspensivos; los silencios se recortan solos a 0,16 s. Ya no se usan voz_timeline.py ni prehook.py.
