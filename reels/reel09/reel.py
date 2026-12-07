# Reel 9 · Arras sin hipoteca: lo que te juegas  (jueves 10/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel09
PRE_HOOK = "arras"
PRE = [("g0", "pre", [
    ("ENCUENTRAS EL PISO,", "Encuentras el piso,"),
    ("TE PIDEN UNA *SEÑAL*", "te piden una señal"),
    ("Y, PARA QUE NO TE LO QUITEN,", "y, para que no te lo quiten,"),
    ("HACES LA TRANSFERENCIA,", "haces la transferencia,"),
    ("*20.000 €* DE ARRAS,", "veinte mil euros de arras,"),
    ("SIN TENER LA *HIPOTECA*.", "sin tener todavía la hipoteca."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("¿Y SI LUEGO EL BANCO", "¿Y si luego el banco"),
        ("TE DICE QUE *NO*?", "te dice que no?"),
    ]),
    ("p1", "profe", [
        ("EN LAS ARRAS *PENITENCIALES*,", "En las arras penitenciales,"),
        ("SI TE ECHAS ATRÁS,", "si te echas atrás,"),
        ("*PIERDES LA SEÑAL*,", "pierdes la señal entera,"),
        ("LOS *20.000 €*,", "los veinte mil euros,"),
    ]),
    ("p2", "profe", [
        ("Y SI SE ECHA ATRÁS", "y si se echa atrás"),
        ("EL VENDEDOR,", "el vendedor,"),
        ("TE LA DEVUELVE *DOBLE*.", "te la devuelve el doble."),
    ]),
    ("p3", "profe", [
        ("Y QUE NO TE DEN", "Y que no te den"),
        ("LA HIPOTECA *NO TE LIBRA*,", "la hipoteca no te libra,"),
        ("SALVO QUE LO DIGA", "salvo que lo diga"),
        ("EL *CONTRATO*.", "el contrato."),
    ]),
    ("p4", "profe", [
        ("ASÍ QUE PRIMERO,", "Así que primero,"),
        ("*HIPOTECA PREAPROBADA*,", "hipoteca preaprobada,"),
        ("Y LUEGO *ARRAS*,", "y luego arras,"),
        ("O UNA *CLÁUSULA*", "o una cláusula"),
        ("QUE TE PROTEJA.", "que te proteja si no te la dan."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y LA MIRAMOS", "y la miramos"),
        ("*ANTES DE LAS ARRAS*.", "antes de las arras."),
    ]),
]

BOARD = [
    ("p1", "Te echas atrás → pierdes la señal", "rojo", False),
    ("p2", "Vendedor se va → te da el doble", "navy", False),
    ("p3", "¿Sin hipoteca? Mira el contrato", "rojo", False),
    ("p4", "1º hipoteca, 2º arras", "verde", True),
]

CIERRE = {"l1": "¿Vas a dar *señal*?", "l2": "Antes, la *hipoteca*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "contrato"
