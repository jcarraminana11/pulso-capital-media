# Reel 10 · Invertir con el dinero del banco (apalancamiento)  (viernes 11/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel10
PRE_HOOK = "ahorro"
PRE = [("g0", "pre", [
    ("LLEVAS AÑOS AHORRANDO", "Llevas años ahorrando"),
    ("Y POR FIN TIENES", "y por fin tienes"),
    ("*45.000 €* EN LA CUENTA,", "cuarenta y cinco mil euros en la cuenta,"),
    ("PERO UN PISO", "pero un piso"),
    ("CUESTA *150.000 €*.", "cuesta ciento cincuenta mil."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("¿Y SI EL BANCO", "¿Y si el banco"),
        ("PONE *EL RESTO*?", "pone el resto?"),
    ]),
    ("p1", "profe", [
        ("CON HIPOTECA AL *80 %*,", "Con una hipoteca al ochenta por ciento,"),
        ("TUS *45.000 €*", "tus cuarenta y cinco mil"),
        ("CUBREN *ENTRADA Y GASTOS*.", "cubren la entrada y los gastos."),
    ]),
    ("p2", "profe", [
        ("SI EL PISO SUBE UN *3 %*,", "Si el piso sube un tres por ciento,"),
        ("GANAS *4.500 €*,", "ganas cuatro mil quinientos,"),
        ("UN *10 %* DE TU DINERO", "o sea, un diez por ciento de tu dinero,"),
        ("SIN CONTAR INTERESES.", "sin contar intereses."),
    ]),
    ("p3", "profe", [
        ("PERO OJO, SI BAJA,", "Pero ojo, si baja,"),
        ("LA PÉRDIDA TAMBIÉN", "la pérdida también"),
        ("SE *MULTIPLICA*,", "se multiplica,"),
        ("Y LA CUOTA HAY QUE", "y la cuota hay que"),
        ("PAGARLA *CADA MES*,", "pagarla cada mes,"),
    ]),
    ("p4", "profe", [
        ("ASÍ QUE *NÚMEROS*", "así que números"),
        ("ANTES DE *COMPRAR*,", "antes de comprar,"),
        ("CON EL *ALQUILER*", "con el alquiler"),
        ("CUBRIENDO LA CUOTA.", "cubriendo la cuota."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y VEMOS SI", "y vemos si"),
        ("*TE ENCAJA*.", "te encaja."),
    ]),
]

BOARD = [
    ("p1", "45.000 € = entrada + gastos", "navy", False),
    ("p2", "Sube 3 % → +4.500 € = 10 % tuyo", "navy", False),
    ("p3", "Si baja, pierdes más", "rojo", False),
    ("p4", "Números antes de comprar", "verde", True),
]

CIERRE = {"l1": "¿Invertir con *hipoteca*?", "l2": "Primero, *números*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "palanca"
