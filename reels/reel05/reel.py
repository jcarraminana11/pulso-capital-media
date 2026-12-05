# Reel 5 · 3 errores que hacen que el banco te diga que no
SEGMENTS = [
    ("h1", "gancho", [
        ("*TRES ERRORES*", "tres errores"),
        ("QUE HACEN QUE", "que hacen que"),
        ("EL BANCO", "el banco"),
        ("TE DIGA *NO*.", "te diga que no."),
    ]),
    ("h2", "gancho", [
        ("*APÚNTALOS*.", "Apúntalos."),
    ]),
    ("p1", "profe", [
        ("UNO:", "Uno:"),
        ("UNA CUOTA", "una cuota"),
        ("DE MÁS DEL *35 %*", "de más del treinta y cinco por ciento"),
        ("DE TU *SUELDO*.", "de tu sueldo."),
        ("AHÍ EL BANCO *FRENA*.", "Ahí el banco frena."),
    ]),
    ("p2", "profe", [
        ("DOS:", "Dos:"),
        ("*DEUDAS*", "deudas"),
        ("QUE NO VES:", "que no ves:"),
        ("EL *COCHE*,", "el coche,"),
        ("LA *TARJETA*", "la tarjeta"),
        ("A PLAZOS...", "a plazos..."),
        ("*TAMBIÉN CUENTAN*.", "también cuentan."),
    ]),
    ("p3", "profe", [
        ("TRES:", "Tres:"),
        ("NO TENER *AHORRADO*", "no tener ahorrado"),
        ("CERCA DEL *30 %*", "cerca del treinta por ciento"),
        ("DEL PRECIO:", "del precio:"),
        ("ENTRADA Y *GASTOS*.", "entrada y gastos."),
    ]),
    ("p4", "profe", [
        ("¿LA *SOLUCIÓN*?", "¿La solución?"),
        ("HAZ EL *ESTUDIO*", "Haz el estudio"),
        ("ANTES DE", "antes de"),
        ("BUSCAR *PISO*.", "buscar piso."),
    ]),
    ("c1", "cierre", [
        ("¿TE LA *DARÍAN*?", "¿Te la darían?"),
        ("ESCRÍBEME", "Escríbeme"),
        ("*ESTUDIO*", "ESTUDIO"),
        ("Y LO MIRAMOS *GRATIS*.", "y lo miramos gratis."),
    ]),
]

BOARD = [
    ("p1", "1. Cuota > 35 % del sueldo", "rojo", False),
    ("p2", "2. Deudas: coche, tarjeta…", "rojo", False),
    ("p3", "3. Sin ahorro (≈30 % precio)", "rojo", False),
    ("p4", "Estudio ANTES de buscar", "verde", True),
]

CIERRE = {"l1": "¿Te *darían* la", "l2": "hipoteca?", "sub": "Lo miramos contigo, gratis"}
HOOK = "sello"

PRE_HOOK = "pulpo"
PRE = [("g0", "pre", [
    ("¿SABÍAS QUE EL *PULPO*", "¿Sabías que el pulpo"),
    ("TIENE *TRES*", "tiene tres"),
    ("*CORAZONES*?", "corazones?"),
    ("CUANDO NADA,", "Cuando nada,"),
    ("UNO SE *PARA*...", "uno se para..."),
    ("¡Y EL PULPO *SIGUE*!", "¡y el pulpo sigue!"),
    ("TU HIPOTECA,", "Tu hipoteca,"),
    ("EN CAMBIO,", "en cambio,"),
    ("SE PARA CON...", "se para con..."),
])]
