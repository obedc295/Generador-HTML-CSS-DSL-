import ply.lex as lex

from .errors import LexicalError

MODISMOS = {
    "chola": "VENTANA",
    "cheque": "BOTON",
    "chunche": "INPUT",
    "casaca": "TEXTO",
    "visaje": "IMAGEN",
    "guacal": "CONTENEDOR",
}

ATRIBUTOS = {
    "chinola": "color",
    "tusa": "fondo",
    "recio": "ancho",
    "palancón": "alto",
    "pata": "margen",
    "macanazo": "tamanho",
    "chainear": "alinear",
    "jetabierta": "placeholder",
    "no_funca": "alt",
    "zape": "click",
    "jalón": "fuente",
}


def canonico_atributo(nombre: str) -> str:
    return ATRIBUTOS.get(nombre.lower(), nombre.lower())


RESERVED = {palabra.capitalize(): tipo for palabra, tipo in MODISMOS.items()}

tokens = (
    list(RESERVED.values())
    + [
        "CADENA",
        "IDENT",
        "NUMERO",
        "COLOR_HEX",
        "LLAVE_ABRE",
        "LLAVE_CIERRA",
        "CORCHETE_ABRE",
        "CORCHETE_CIERRA",
        "COMA",
        "IGUAL",
    ]
)

t_LLAVE_ABRE = r"\{"
t_LLAVE_CIERRA = r"\}"
t_CORCHETE_ABRE = r"\["
t_CORCHETE_CIERRA = r"\]"
t_COMA = r","
t_IGUAL = r"="

t_ignore = " \t"


def t_COLOR_HEX(t):
    r"\#[0-9a-fA-F]{6}"
    return t


def t_CADENA(t):
    r"\"([^\"\\]|\\.)*\""
    return t


def t_NUMERO(t):
    r"\d+(\.\d+)?"
    t.value = float(t.value) if "." in t.value else int(t.value)
    return t


def t_IDENT(t):
    r"[A-Za-z_áéíóúüñÁÉÍÓÚÜÑ][A-Za-z0-9_áéíóúüñÁÉÍÓÚÜÑ]*"
    t.type = RESERVED.get(t.value, "IDENT")
    return t


def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)


def t_COMMENT(t):
    r"\#[^\n]*"
    pass


def t_error(t):
    raise LexicalError(
        f"caracter ilegal {t.value[0]!r}", line=t.lineno, column=t.lexpos
    )


def build_lexer():
    import sys

    return lex.lex(module=sys.modules[__name__])


if __name__ == "__main__":
    lexer = build_lexer()
    lexer.input('Chola "Mi App" { Cheque "Guardar" [chinola=azul] }')
    for tok in lexer:
        print(tok)
