# Reel 8 · ¿Cuánto deberías pagar por un piso para alquilar?  (miércoles 09/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel08
PRE_HOOK = "anuncio"
PRE = [("g0", "pre", [
    ("VES ESTE ANUNCIO,", "Ves este anuncio,"),
    ("PISO EN *ZARAGOZA*,", "piso en Zaragoza,"),
    ("*180.000 €*,", "ciento ochenta mil euros,"),
    ("Y PONE *IDEAL INVERSORES*,", "y pone ideal para inversores,"),
    ("ALQUILADO A *750 €*.", "alquilado a setecientos cincuenta al mes."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("PERO, ¿*CUÁNTO* DEBERÍAS", "Pero, ¿cuánto deberías"),
        ("PAGAR DE VERDAD?", "pagar de verdad?"),
    ]),
    ("p1", "profe", [
        ("MULTIPLICA EL ALQUILER", "Multiplica el alquiler"),
        ("POR *12*,", "por doce,"),
        ("SON *9.000 €* AL AÑO,", "y son nueve mil euros al año,"),
    ]),
    ("p2", "profe", [
        ("DIVÍDELO ENTRE EL PRECIO", "divídelo entre el precio"),
        ("Y TE DA UN *5 %*", "y te da un cinco por ciento"),
        ("BRUTO,", "bruto,"),
        ("QUE PARECE *BIEN*,", "que parece bien,"),
        ("PERO ES ANTES DE GASTOS,", "pero es antes de gastos,"),
    ]),
    ("p3", "profe", [
        ("Y DE AHÍ SALEN EL *IBI*,", "y de ahí todavía salen el IBI,"),
        ("LA *COMUNIDAD*,", "la comunidad,"),
        ("EL SEGURO, LAS *REPARACIONES*", "el seguro, las reparaciones"),
        ("Y LOS MESES *VACÍOS*.", "y los meses que esté vacío."),
    ]),
    ("p4", "profe", [
        ("SI BUSCAS UN *6 %*,", "Si buscas un seis por ciento,"),
        ("EL MÁXIMO QUE DEBERÍAS", "el máximo que deberías"),
        ("PAGAR ES *150.000 €*,", "pagar es ciento cincuenta mil,"),
        ("NO *180.000 €*.", "no ciento ochenta mil."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y HACEMOS", "y hacemos"),
        ("*LOS NÚMEROS* CONTIGO.", "los números contigo."),
    ]),
]

BOARD = [
    ("p1", "750 € × 12 = 9.000 €/año", "navy", False),
    ("p2", "9.000 / 180.000 = 5 % bruto", "navy", False),
    ("p3", "− IBI, comunidad, seguro, vacíos", "rojo", False),
    ("p4", "Para un 6 %: máx. 150.000 €", "verde", True),
]

CIERRE = {"l1": "¿Es buena *compra*?", "l2": "Haz los *números*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "calculadora"
