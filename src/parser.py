import ply.yacc as yacc

from .ast import Boton, Contenedor, Imagen, Input, Programa, Texto
from .errors import SyntaxErrorDSL
from .lexer import tokens
from .modismos import canonico_atributo


def p_programa(p):
    """programa : VENTANA CADENA LLAVE_ABRE cuerpo LLAVE_CIERRA"""
    p[0] = Programa(titulo=p[2].strip('"'), cuerpo=p[4], line=p.lineno(1))


def p_cuerpo_lista(p):
    """cuerpo : elemento cuerpo"""
    p[0] = [p[1]] + p[2]


def p_cuerpo_vacio(p):
    """cuerpo : empty"""
    p[0] = []


def p_elemento_boton(p):
    """elemento : BOTON CADENA atributos"""
    p[0] = Boton(texto=p[2].strip('"'), atributos=p[3], line=p.lineno(1))


def p_elemento_input(p):
    """elemento : INPUT CADENA atributos"""
    p[0] = Input(etiqueta=p[2].strip('"'), atributos=p[3], line=p.lineno(1))


def p_elemento_texto(p):
    """elemento : TEXTO CADENA atributos"""
    p[0] = Texto(contenido=p[2].strip('"'), atributos=p[3], line=p.lineno(1))


def p_elemento_imagen(p):
    """elemento : IMAGEN CADENA atributos"""
    p[0] = Imagen(fuente=p[2].strip('"'), atributos=p[3], line=p.lineno(1))


def p_elemento_contenedor(p):
    """elemento : CONTENEDOR CADENA atributos LLAVE_ABRE cuerpo LLAVE_CIERRA"""
    p[0] = Contenedor(
        nombre=p[2].strip('"'),
        atributos=p[3],
        hijos=p[5],
        line=p.lineno(1),
    )


def p_atributos_conjunto(p):
    """atributos : CORCHETE_ABRE lista_atributos CORCHETE_CIERRA"""
    p[0] = p[2]


def p_atributos_vacio(p):
    """atributos : empty"""
    p[0] = {}


def p_lista_atributos(p):
    """lista_atributos : atributo resto_atributos"""
    p[0] = {**p[1], **p[2]}


def p_resto_atributos(p):
    """resto_atributos : COMA lista_atributos"""
    p[0] = p[2]


def p_resto_atributos_empty(p):
    """resto_atributos : empty"""
    p[0] = {}


def p_atributo(p):
    """atributo : IDENT IGUAL valor"""
    p[0] = {canonico_atributo(p[1]): p[3]}


def p_valor_cadena(p):
    """valor : CADENA"""
    p[0] = p[1].strip('"')


def p_valor_numero(p):
    """valor : NUMERO"""
    p[0] = p[1]


def p_valor_color(p):
    """valor : COLOR_HEX"""
    p[0] = p[1]


def p_valor_ident(p):
    """valor : IDENT"""
    p[0] = p[1]


def p_empty(p):
    """empty :"""
    p[0] = None


def p_error(p):
    if p is None:
        raise SyntaxErrorDSL("fin de archivo inesperado")
    raise SyntaxErrorDSL(
        f"token inesperado {p.type} ({p.value!r})", line=p.lineno
    )


def build_parser():
    import sys

    return yacc.yacc(
        module=sys.modules[__name__], debug=False, write_tables=False
    )
