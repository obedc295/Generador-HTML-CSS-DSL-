from html import escape

from .ast import Boton, Contenedor, Imagen, Input, Programa, Texto
from .errors import SemanticError

COLORES = {
    "azul": "#0066cc",
    "rojo": "#cc3333",
    "verde": "#339966",
    "amarillo": "#e6b800",
    "negro": "#222222",
    "blanco": "#ffffff",
    "gris": "#888888",
}


class HTMLGenerator:
    def __init__(self):
        self.styles = []
        self.counter = 0

    def generate(self, node: Programa) -> str:
        body = self._render_children(node.cuerpo)
        css = "\n".join(self.styles)
        return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(node.titulo)}</title>
  <style>
{css}
  </style>
</head>
<body>
{body}
</body>
</html>
"""

    def _render_children(self, hijos):
        return "\n".join(self._render(h) for h in hijos)

    def _render(self, node):
        if isinstance(node, Boton):
            return self._render_boton(node)
        if isinstance(node, Input):
            return self._render_input(node)
        if isinstance(node, Texto):
            return self._render_texto(node)
        if isinstance(node, Imagen):
            return self._render_imagen(node)
        if isinstance(node, Contenedor):
            return self._render_contenedor(node)
        raise SemanticError(f"nodo no soportado: {type(node).__name__}")

    def _css_class(self, node, tag):
        self.counter += 1
        name = f"{tag}-{self.counter}"
        rules = self._style_rules(node.atributos)
        if rules:
            self.styles.append(f"  .{name} {{ {rules} }}")
        return name

    def _style_rules(self, attrs):
        props = []
        for key, value in attrs.items():
            if key == "color":
                props.append(f"color: {self._color(value)}")
            elif key == "fondo":
                props.append(f"background-color: {self._color(value)}")
            elif key == "ancho":
                props.append(f"width: {self._size(value)}")
            elif key == "alto":
                props.append(f"height: {self._size(value)}")
            elif key == "margen":
                props.append(f"margin: {self._size(value)}")
            elif key == "alinear":
                props.append(f"text-align: {value}")
            elif key == "tamanho":
                props.append(f"font-size: {self._size(value)}")
        return "; ".join(props)

    def _color(self, value):
        if value.startswith("#"):
            return value
        if value in COLORES:
            return COLORES[value]
        raise SemanticError(f"color desconocido: {value!r}")

    def _size(self, value):
        if isinstance(value, (int, float)):
            return f"{value}px"
        text = str(value)
        if text == "auto":
            return text
        if text[-1:] in ("px", "%", "em", "rem", "vh", "vw"):
            return text
        if text.replace(".", "", 1).isdigit():
            return f"{text}px"
        raise SemanticError(f"medida invalida: {value!r}")

    def _render_boton(self, node):
        cls = self._css_class(node, "boton")
        attrs = "".join(self._extra_attr(k, v) for k, v in node.atributos.items())
        return f'    <button class="{cls}"{attrs}>{escape(node.texto)}</button>'

    def _render_input(self, node):
        cls = self._css_class(node, "input")
        ident = "input-" + str(self.counter)
        attrs = "".join(self._extra_attr(k, v) for k, v in node.atributos.items())
        return (
            f'    <label class="{cls}" for="{ident}">{escape(node.etiqueta)}</label>\n'
            f'    <input class="{cls}" id="{ident}" type="text"{attrs}>'
        )

    def _render_texto(self, node):
        cls = self._css_class(node, "texto")
        return f'    <p class="{cls}">{escape(node.contenido)}</p>'

    def _render_imagen(self, node):
        cls = self._css_class(node, "imagen")
        alt = node.atributos.get("alt", "")
        return (
            f'    <img class="{cls}" src="{escape(node.fuente)}" '
            f'alt="{escape(str(alt))}">'
        )

    def _render_contenedor(self, node):
        cls = self._css_class(node, "contenedor")
        hijos = self._render_children(node.hijos)
        inner = "\n".join("  " + linea for linea in hijos.splitlines()) if hijos else ""
        return f'    <div class="{cls}">\n{inner}\n    </div>'

    def _extra_attr(self, key, value):
        if key == "click":
            return f' onclick="{escape(str(value))}()"'
        if key == "placeholder":
            return f' placeholder="{escape(str(value))}"'
        if key == "fuente":
            return f' src="{escape(str(value))}"'
        return ""
