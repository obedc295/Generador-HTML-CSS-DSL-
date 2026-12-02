import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from main import compilar
from src.errors import LexicalError, SemanticError, SyntaxErrorDSL
from src.lexer import build_lexer
from src.modismos import MODISMOS, ATRIBUTOS
from src.parser import build_parser


def tokens_de(source):
    lexer = build_lexer()
    lexer.input(source)
    return [(t.type, t.value) for t in lexer]


def ast_de(source):
    return build_parser().parse(source, lexer=build_lexer())


class TestModismos(unittest.TestCase):
    def test_diccionario_widgets(self):
        esperado = {
            "VENTANA",
            "BOTON",
            "INPUT",
            "TEXTO",
            "IMAGEN",
            "CONTENEDOR",
        }
        self.assertEqual(set(MODISMOS.values()), esperado)

    def test_diccionario_atributos(self):
        self.assertEqual(ATRIBUTOS["chinola"], "color")
        self.assertEqual(ATRIBUTOS["zape"], "click")
        self.assertEqual(ATRIBUTOS["jetabierta"], "placeholder")
        self.assertEqual(ATRIBUTOS["brazada"], "ancho")
        self.assertEqual(ATRIBUTOS["tusa"], "fondo")

    def test_ventana_es_chola(self):
        self.assertEqual(MODISMOS["chola"], "VENTANA")
        self.assertNotIn("pucha", MODISMOS)


class TestLexer(unittest.TestCase):
    def test_tokens_basicos(self):
        toks = tokens_de('Chola "App" { }')
        tipos = [t[0] for t in toks]
        self.assertEqual(tipos, ["VENTANA", "CADENA", "LLAVE_ABRE", "LLAVE_CIERRA"])

    def test_todos_los_widgets(self):
        for palabra, tipo in MODISMOS.items():
            toks = tokens_de(palabra.capitalize())
            self.assertEqual(toks[0][0], tipo, palabra)

    def test_atributos_con_acento(self):
        toks = tokens_de("palancón")
        self.assertEqual(toks[0][0], "IDENT")
        self.assertEqual(toks[0][1], "palancón")

    def test_error_lexico(self):
        with self.assertRaises(LexicalError):
            tokens_de("Chola @ {")


class TestParser(unittest.TestCase):
    def test_programa_vacio(self):
        ast = ast_de('Chola "App" { }')
        self.assertEqual(ast.titulo, "App")
        self.assertEqual(ast.cuerpo, [])

    def test_boton_con_atributos(self):
        ast = ast_de('Chola "App" { Cheque "Ok" [chinola=azul, zape=ok] }')
        boton = ast.cuerpo[0]
        self.assertEqual(boton.atributos["color"], "azul")
        self.assertEqual(boton.atributos["click"], "ok")

    def test_anidamiento(self):
        src = 'Chola "App" { Troja "c" { Paja "h" } }'
        ast = ast_de(src)
        cont = ast.cuerpo[0]
        self.assertEqual(len(cont.hijos), 1)
        self.assertEqual(cont.hijos[0].contenido, "h")

    def test_error_sintactico(self):
        with self.assertRaises(SyntaxErrorDSL):
            ast_de('Chola "App" { Cheque }')


class TestCodegen(unittest.TestCase):
    def test_html_basico(self):
        html = compilar('Chola "Mi App" { Cheque "Guardar" [chinola=azul] }')
        self.assertIn("<title>Mi App</title>", html)
        self.assertIn("<button", html)
        self.assertIn("Guardar", html)
        self.assertIn("color: #0066cc", html)

    def test_input_genera_label(self):
        html = compilar('Chola "App" { Chunche "Nombre" [jetabierta="Escriba"] }')
        self.assertIn("<label", html)
        self.assertIn("<input", html)
        self.assertIn('placeholder="Escriba"', html)

    def test_imagen(self):
        html = compilar(
            'Chola "App" { Visaje "img.png" [perra="Foto"] }'
        )
        self.assertIn("<img", html)
        self.assertIn('src="img.png"', html)
        self.assertIn('alt="Foto"', html)

    def test_contenedor_anidado(self):
        src = 'Chola "App" { Troja "c" { Paja "hola" } }'
        html = compilar(src)
        self.assertIn("<div", html)
        self.assertIn("hola", html)

    def test_color_invalido(self):
        with self.assertRaises(SemanticError):
            compilar('Chola "App" { Cheque "x" [chinola=morado] }')

    def test_medida_invalida(self):
        with self.assertRaises(SemanticError):
            compilar('Chola "App" { Cheque "x" [brazada=grande] }')


class TestEjemplos(unittest.TestCase):
    def test_ejemplos_compilan(self):
        base = Path(__file__).resolve().parents[1] / "examples"
        archivos = list(base.glob("*.guacamaya"))
        self.assertGreaterEqual(len(archivos), 3)
        for ruta in archivos:
            with self.subTest(ruta=ruta.name):
                html = compilar(ruta.read_text(encoding="utf-8"))
                self.assertIn("</html>", html)


if __name__ == "__main__":
    unittest.main()
