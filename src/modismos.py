MODISMOS = {
    "chola": "VENTANA",
    "cheque": "BOTON",
    "chunche": "INPUT",
    "paja": "TEXTO",
    "visaje": "IMAGEN",
    "troja": "CONTENEDOR",
}

ATRIBUTOS = {
    "chinola": "color",
    "tusa": "fondo",
    "brazada": "ancho",
    "palancón": "alto",
    "pata": "margen",
    "macanazo": "tamanho",
    "chainear": "alinear",
    "jetabierta": "placeholder",
    "perra": "alt",
    "zape": "click",
    "jalón": "fuente",
}


def canonico_atributo(nombre: str) -> str:
    return ATRIBUTOS.get(nombre.lower(), nombre.lower())
