import ply.lex as lex

from .errors import LexicalError

RESERVED = {
    "Ventana": "VENTANA",
    "Boton": "BOTON",
    "Input": "INPUT",
    "Texto": "TEXTO",
    "Imagen": "IMAGEN",
    "Contenedor": "CONTENEDOR",
}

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
    r"[A-Za-z_][A-Za-z0-9_]*"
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
    lexer.input('Ventana "Mi App" { Boton "Guardar" [color=azul] }')
    for tok in lexer:
        print(tok)
