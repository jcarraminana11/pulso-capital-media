# Reel 13 · Aval ICO: hipoteca hasta el 100 % para jóvenes  (lunes 14/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel13
# Fuente: El Español 18/03/2026 (aval 20 %, hasta 100 %, <35 años o familias con menores, patrimonio ≤ 100.000 €, hasta 31/12/2027)
PRE_HOOK = "simulador"
PRE = [("g0", "pre", [
    ("TIENES *30 AÑOS*,", "Tienes treinta años,"),
    ("UN BUEN TRABAJO,", "un buen trabajo,"),
    ("PAGAS ALQUILER,", "pagas alquiler,"),
    ("PERO EL BANCO TE PIDE", "pero el banco te pide"),
    ("CASI EL *30 %* DEL PISO", "casi el treinta por ciento del piso"),
    ("Y NO LO TIENES.", "y eso no lo tienes."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("AQUÍ ENTRA", "Aquí entra"),
        ("EL *AVAL ICO*.", "el aval ICO."),
    ]),
    ("p1", "profe", [
        ("SI TIENES MENOS", "Si tienes menos"),
        ("DE *35 AÑOS*", "de treinta y cinco años"),
        ("O HIJOS A CARGO,", "o hijos a cargo,"),
    ]),
    ("p2", "profe", [
        ("EL ESTADO AVALA", "el Estado avala"),
        ("EL *20 %* DE LA HIPOTECA,", "el veinte por ciento de la hipoteca,"),
        ("Y ESA ES LA *ENTRADA*", "y esa es justo la entrada"),
        ("QUE TE FALTA,", "que te falta,"),
    ]),
    ("p3", "profe", [
        ("Y PUEDES FINANCIAR", "y puedes financiar"),
        ("HASTA EL *100 %*.", "hasta el cien por cien."),
    ]),
    ("p4", "profe", [
        ("PERO LOS *GASTOS*", "Pero los gastos"),
        ("LOS SIGUES PAGANDO TÚ,", "los sigues pagando tú,"),
        ("Y HAY *LÍMITES*", "y hay límites"),
        ("DE PATRIMONIO E INGRESOS.", "de patrimonio y de ingresos."),
    ]),
    ("p5", "profe", [
        ("SE PUEDE PEDIR HASTA", "Se puede pedir hasta"),
        ("FINALES DE *2027*", "finales de dos mil veintisiete"),
        ("EN LOS BANCOS ADHERIDOS.", "en los bancos adheridos."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y MIRAMOS", "y miramos"),
        ("*SI TE ENCAJA*.", "si te encaja."),
    ]),
]

BOARD = [
    ("p1", "Menos de 35 años o hijos a cargo", "navy", False),
    ("p2", "El Estado avala el 20 %", "navy", False),
    ("p3", "Financias hasta el 100 %", "verde", False),
    ("p4", "Gastos aparte + límites", "rojo", False),
    ("p5", "Plazo: hasta el 31/12/2027", "verde", True),
]

CIERRE = {"l1": "¿Menos de *35 años*?", "l2": "Mira el *aval ICO*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "llave"
