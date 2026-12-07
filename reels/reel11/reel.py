# Reel 11 · Paga extra: ¿amortizar en cuota o en plazo?  (sábado 12/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel11
# Cálculo: 150.000 € al 2,55 % fijo a 30 años (cuota 596,59 €); amortizas 10.000 € al final del año 5.
PRE_HOOK = "paga"
PRE = [("g0", "pre", [
    ("TE LLEGA LA *PAGA EXTRA*", "Te llega la paga extra"),
    ("DE *DICIEMBRE*,", "de diciembre,"),
    ("LA JUNTAS CON LO AHORRADO", "la juntas con lo que tenías ahorrado,"),
    ("Y YA SON *10.000 €*,", "y ya son diez mil euros,"),
    ("Y PIENSAS: VENGA, SE LOS METO", "y piensas, venga, se los meto"),
    ("A LA *HIPOTECA*.", "a la hipoteca."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("PERO, ¿EN *CUOTA*", "Pero, ¿en cuota"),
        ("O EN *PLAZO*?", "o en plazo?"),
    ]),
    ("p1", "profe", [
        ("HIPOTECA DE *150.000 €*", "Hipoteca de ciento cincuenta mil"),
        ("AL *2,55 %* A 30 AÑOS", "al dos coma cincuenta y cinco a treinta años"),
        ("Y AMORTIZAS EN EL *AÑO 5*.", "y amortizas en el año cinco."),
    ]),
    ("p2", "profe", [
        ("EN CUOTA, PAGAS", "En cuota, pagas"),
        ("*45 €* MENOS AL MES", "cuarenta y cinco euros menos al mes"),
        ("Y AHORRAS *3.500 €*.", "y te ahorras unos tres mil quinientos de intereses."),
    ]),
    ("p3", "profe", [
        ("PERO MIRA LA *COMISIÓN*,", "Pero mira la comisión,"),
        ("EN FIJA, HASTA UN *2 %*,", "en fija, hasta un dos por ciento,"),
        ("O SEA, *200 €*.", "o sea, doscientos euros."),
    ]),
    ("p4", "profe", [
        ("Y EN *PLAZO* ACABAS", "Y en plazo acabas"),
        ("*2 AÑOS Y MEDIO* ANTES", "dos años y medio antes"),
        ("Y AHORRAS *8.300 €*.", "y te ahorras unos ocho mil trescientos."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y TE HACEMOS", "y te hacemos"),
        ("*LOS NÚMEROS*.", "los números."),
    ]),
]

BOARD = [
    ("p1", "150.000 € · 2,55 % · 30 años", "navy", False),
    ("p2", "Cuota: −45 €/mes, ahorras 3.500 €", "navy", False),
    ("p3", "Comisión fija: hasta 2 %", "rojo", False),
    ("p4", "Plazo: −2,5 años, ahorras 8.300 €", "verde", True),
]

CIERRE = {"l1": "¿Te sobra *dinero*?", "l2": "Amortiza con *cabeza*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "balanza"
