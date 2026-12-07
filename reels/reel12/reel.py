# Reel 12 · 5 formas de invertir en vivienda  (domingo 13/12/2026, 20:00)
# Voz fluida en una sola toma: python3 pipeline/voz.py reels/reel12
PRE_HOOK = "nomina"
PRE = [("g0", "pre", [
    ("COBRAS LA *NÓMINA*,", "Cobras la nómina,"),
    ("PAGAS EL ALQUILER, LA LUZ,", "pagas el alquiler, la luz,"),
    ("EL MÓVIL Y LA COMPRA,", "el móvil y la compra,"),
    ("Y LO POCO QUE TE SOBRA", "y lo poco que te sobra"),
    ("SE QUEDA AHÍ *PARADO*", "se queda ahí parado"),
    ("EN LA CUENTA,", "en la cuenta,"),
    ("*MES TRAS MES*.", "mes tras mes."),
])]

SEGMENTS = [
    ("h1", "gancho", [
        ("¿Y SI ESE DINERO", "¿Y si ese dinero"),
        ("*TRABAJARA* PARA TI?", "trabajara para ti?"),
    ]),
    ("p1", "profe", [
        ("UNO, *COMPRAR Y ALQUILAR*", "Uno, comprar y alquilar"),
        ("EL PISO ENTERO,", "el piso entero, lo más sencillo,"),
    ]),
    ("p2", "profe", [
        ("DOS, POR *HABITACIONES*,", "dos, por habitaciones,"),
        ("QUE DA MÁS", "que da más"),
        ("PERO EXIGE MÁS *GESTIÓN*,", "pero exige más gestión,"),
    ]),
    ("p3", "profe", [
        ("TRES, COMPRAR, *REFORMAR*", "tres, comprar, reformar"),
        ("Y VENDER,", "y vender,"),
        ("SI SABES DE *OBRAS*,", "si sabes de obras,"),
    ]),
    ("p4", "profe", [
        ("CUATRO, *GARAJES Y TRASTEROS*,", "cuatro, garajes y trasteros,"),
        ("CON MENOS DINERO DE ENTRADA,", "con menos dinero de entrada,"),
    ]),
    ("p5", "profe", [
        ("Y CINCO, EMPEZAR", "y cinco, empezar"),
        ("POR *TU PROPIA CASA*", "por tu propia casa"),
        ("Y DEJAR DE PAGAR *ALQUILER*,", "y dejar de pagar alquiler,"),
        ("QUE ES LA *PRIMERA INVERSIÓN*.", "que es la primera inversión."),
    ]),
    ("c1", "cierre", [
        ("ESCRÍBEME *ESTUDIO*", "Escríbeme ESTUDIO"),
        ("Y VEMOS", "y vemos"),
        ("*POR DÓNDE EMPEZAR*.", "por dónde empezar."),
    ]),
]

BOARD = [
    ("p1", "1. Comprar y alquilar", "navy", False),
    ("p2", "2. Por habitaciones (+ gestión)", "navy", False),
    ("p3", "3. Comprar, reformar y vender", "navy", False),
    ("p4", "4. Garajes y trasteros", "navy", False),
    ("p5", "5. Empieza por tu casa", "verde", True),
]

CIERRE = {"l1": "¿Por dónde *empiezo*?", "l2": "Lo vemos *contigo*", "sub": "Estudio gratis y sin compromiso"}
HOOK = "cinco"
