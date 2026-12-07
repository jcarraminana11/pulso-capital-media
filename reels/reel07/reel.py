# Reel 7 · Tasación baja: ¿quién pone la diferencia?  (martes 08/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel07
PRE_HOOK = "tasacion"
PRE = [("g0", "pre", [
    ("ENCUENTRAS TU PISO", "Encuentras tu piso"),
    ("POR *200.000 €*,", "por doscientos mil euros,"),
    ("LO TIENES TODO HECHO,", "lo tienes todo hecho,"),
    ("LAS *ARRAS* FIRMADAS,", "las arras firmadas,"),
    ("Y TE LLEGA EL CORREO", "y te llega el correo"),
    ("DE LA *TASADORA*:", "de la tasadora,"),
    ("VALE *180.000 €*.", "y dice que vale ciento ochenta mil."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("¿Y AHORA QUIÉN PONE", "¿Y ahora quién pone"),
        ("LA *DIFERENCIA*?", "la diferencia?"),
    ]),
    ("p1", "profe", [
        ("EL BANCO TE PRESTA", "El banco te presta"),
        ("EL *80 %*", "el ochenta por ciento,"),
        ("Y NORMALMENTE SOBRE", "y normalmente sobre"),
        ("EL VALOR DE *TASACIÓN*,", "el valor de tasación,"),
        ("NO SOBRE EL PRECIO,", "no sobre el precio que pagas,"),
    ]),
    ("p2", "profe", [
        ("ASÍ QUE EN VEZ DE", "así que en vez de"),
        ("*160.000 €*", "ciento sesenta mil"),
        ("TE DA *144.000 €*,", "te da ciento cuarenta y cuatro mil,"),
    ]),
    ("p3", "profe", [
        ("Y TÚ TIENES QUE PONER", "y tú tienes que poner"),
        ("*16.000 €* MÁS", "dieciséis mil euros más"),
        ("QUE NO TENÍAS *PREVISTOS*.", "que no tenías previstos."),
    ]),
    ("p4", "profe", [
        ("PERO NO TODO ESTÁ PERDIDO,", "Pero no todo está perdido,"),
        ("PUEDES PEDIR", "puedes pedir"),
        ("*OTRA TASACIÓN*", "otra tasación"),
        ("O NEGOCIAR EL *PRECIO*", "o negociar el precio"),
        ("CON EL VENDEDOR.", "con el vendedor."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y LO MIRAMOS", "y lo miramos"),
        ("*ANTES* DE QUE FIRMES", "antes de que firmes"),
        ("NADA.", "nada."),
    ]),
]

BOARD = [
    ("p1", "Te prestan el 80 % de la tasación", "navy", False),
    ("p2", "Tasan 180.000 → prestan 144.000", "navy", False),
    ("p3", "Tú pones 16.000 € más", "rojo", False),
    ("p4", "Otra tasación o negociar precio", "verde", True),
]

CIERRE = {"l1": "¿Tasación *baja*?", "l2": "Tiene *solución*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "hueco"
