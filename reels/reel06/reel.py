# Reel 6 · ¿Y si tu alquiler pagara una casa tuya?  (lunes 07/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel06
PRE_HOOK = "alquiler"
PRE = [("g0", "pre", [
    ("ESTE MES VUELVES A PAGAR", "Este mes vuelves a pagar"),
    ("*800 €* DE ALQUILER,", "ochocientos euros de alquiler,"),
    ("Y EL SIGUIENTE,", "y el siguiente,"),
    ("Y EL SIGUIENTE,", "y el siguiente,"),
    ("Y EN *5 AÑOS*", "y en cinco años"),
    ("SON *48.000 €*", "son cuarenta y ocho mil euros"),
    ("QUE *NO VUELVEN*.", "que no vuelven."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("¿Y SI ESOS *800 €*", "¿Y si esos ochocientos euros"),
        ("PAGARAN UNA CASA", "pagaran una casa"),
        ("*TUYA*?", "tuya?"),
    ]),
    ("p1", "profe", [
        ("CON *800 €* DE CUOTA,", "Con ochocientos euros de cuota,"),
        ("A *30 AÑOS*", "a treinta años"),
        ("Y AL *2,55 %* FIJO,", "y al dos coma cincuenta y cinco por ciento fijo,"),
        ("EL BANCO TE PRESTA", "el banco te presta"),
        ("UNOS *200.000 €*.", "unos doscientos mil euros."),
    ]),
    ("p2", "profe", [
        ("PERO NECESITAS", "Pero necesitas"),
        ("TENER *AHORRADO*", "tener ahorrado"),
        ("CERCA DEL *30 %*", "cerca del treinta por ciento"),
        ("DEL PRECIO,", "del precio,"),
    ]),
    ("p3", "profe", [
        ("Y QUE ESA CUOTA", "y que esa cuota"),
        ("NO PASE DEL *35 %*", "no pase del treinta y cinco por ciento"),
        ("DE TU SUELDO:", "de tu sueldo,"),
        ("UNOS *2.300 €* NETOS.", "o sea, unos dos mil trescientos euros netos al mes."),
    ]),
    ("p4", "profe", [
        ("¿TE SALEN", "¿Te salen"),
        ("LOS *NÚMEROS*?", "los números?"),
        ("PUES A LO MEJOR", "Pues a lo mejor"),
        ("YA PUEDES *COMPRAR*.", "ya puedes comprar."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y HACEMOS", "y hacemos"),
        ("*TUS NÚMEROS*.", "tus números."),
    ]),
]

BOARD = [
    ("p1", "Cuota 800 € → te prestan ≈ 200.000 €", "navy", False),
    ("p2", "Ahorro: ≈ 30 % del precio", "rojo", False),
    ("p3", "Sueldo: ≈ 2.300 € netos/mes", "rojo", False),
    ("p4", "¿Te salen? ¡A comprar!", "verde", True),
]

CIERRE = {"l1": "¿Pagas *alquiler*?", "l2": "Haz tus *números*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "casa"
