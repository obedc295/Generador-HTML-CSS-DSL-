from dataclasses import dataclass, field


@dataclass
class Node:
    line: int = 0


@dataclass
class Programa(Node):
    titulo: str = ""
    cuerpo: list = field(default_factory=list)


@dataclass
class Boton(Node):
    texto: str = ""
    atributos: dict = field(default_factory=dict)


@dataclass
class Input(Node):
    etiqueta: str = ""
    atributos: dict = field(default_factory=dict)


@dataclass
class Texto(Node):
    contenido: str = ""
    atributos: dict = field(default_factory=dict)


@dataclass
class Imagen(Node):
    fuente: str = ""
    atributos: dict = field(default_factory=dict)


@dataclass
class Contenedor(Node):
    nombre: str = ""
    atributos: dict = field(default_factory=dict)
    hijos: list = field(default_factory=list)
