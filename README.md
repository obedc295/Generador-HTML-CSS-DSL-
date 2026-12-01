# guacamaya

**DSL para describir layouts visuales → HTML/CSS limpio**

Proyecto final del curso de Compiladores (III PAC 2026). `guacamaya` es un lenguaje de dominio específico (DSL) ultra simplificado: escribes una interfaz con palabras como `Ventana`, `Boton` o `Input`, y un traductor en Python la convierte en un archivo HTML/CSS ejecutable en el navegador.

## Requisitos

- Python 3.10+
- [PLY 3.11+](https://www.dabeaz.com/ply/) (Python Lex-Yacc)

## Instalación

```bash
git clone <url-del-repo>
cd guacamaya
pip install -r requirements.txt
```

## Uso

```bash
python3 main.py <archivo.guacamaya> [-o salida.html]
```

| Parámetro | Descripción |
|-----------|-------------|
| `entrada` | archivo `.guacamaya` a compilar |
| `-o`, `--salida` | archivo HTML de salida (por defecto: nombre del entrada con `.html`) |

Ejemplo:

```bash
python3 main.py examples/ejemplo1_basico.guacamaya -o output/ejemplo1.html
```

Luego abre `output/ejemplo1.html` en el navegador.

## El lenguaje

```
Ventana "Mi App" {
    Texto "Bienvenido a guacamaya" [tamanho=24, alinear=center]
    Boton "Guardar" [color=azul, fondo=blanco, click=guardarDatos]
    Input "Nombre" [placeholder="Escriba su nombre", ancho=300]
}
```

### Palabras clave

| Palabra | Genera |
|---------|--------|
| `Ventana "título" { ... }` | documento HTML raíz con `<title>` |
| `Boton "texto"` | `<button>` |
| `Input "etiqueta"` | `<label>` + `<input>` |
| `Texto "contenido"` | `<p>` |
| `Imagen "src"` | `<img>` |
| `Contenedor "nombre" { ... }` | `<div>` anidado |

### Atributos

Se escriben entre corchetes, separados por coma: `[color=azul, ancho=300]`

| Atributo | Significado | Salida CSS |
|----------|-------------|------------|
| `color` | color de texto | `color:` |
| `fondo` | color de fondo | `background-color:` |
| `ancho` / `alto` | dimensiones (`300`, `300px`, `50%`, `auto`) | `width:` / `height:` |
| `margen` | margen exterior | `margin:` |
| `tamanho` | tamaño de fuente | `font-size:` |
| `alinear` | `left` / `center` / `right` | `text-align:` |
| `placeholder` | texto guía del input | atributo HTML |
| `alt` | texto alternativo de imagen | atributo HTML |
| `click` | nombre de función | `onclick="fn()"` |

Colores nombrados: `azul`, `rojo`, `verde`, `amarillo`, `negro`, `blanco`, `gris`, o hex `#RRGGBB`.

Comentarios: línea que inicia con `#`.

## Ejemplos

| Archivo | Contenido |
|---------|-----------|
| `examples/ejemplo1_basico.guacamaya` | título, texto, botón e input |
| `examples/ejemplo2_formulario.guacamaya` | formulario con contenedores anidados |
| `examples/ejemplo3_layout.guacamaya` | galería con imágenes y layout |

Los HTML ya generados de estos ejemplos están en `output/`.

## Arquitectura

```
archivo .guacamaya
        │
        ▼
┌─────────────┐  tokens  ┌─────────────┐  AST  ┌─────────────┐  HTML/CSS
│   lexer.py  │ ───────► │  parser.py  │ ────► │  codegen.py │ ───────► salida
│  (ply.lex)  │          │ (ply.yacc)  │       │ (semántica) │
└─────────────┘          └─────────────┘       └─────────────┘
```

| Archivo | Responsabilidad |
|---------|-----------------|
| `src/lexer.py` | análisis léxico: tokens, palabras reservadas, patrones regex |
| `src/parser.py` | análisis sintáctico: reglas de producción → AST |
| `src/ast.py` | nodos del árbol de sintaxis abstracta |
| `src/codegen.py` | análisis semántico y generación de HTML/CSS |
| `src/errors.py` | excepciones con número de línea |
| `main.py` | interfaz de línea de comandos |

## Estructura del repositorio

```
guacamaya/
├── main.py
├── requirements.txt
├── ROADMAP.md
├── src/
├── examples/
├── tests/
└── output/
```

## Licencia

Proyecto académico — curso de Compiladores, UNAH.
