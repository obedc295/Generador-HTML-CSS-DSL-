# guacamaya

**DSL para describir layouts visuales → HTML/CSS limpio**

Proyecto final del curso de Compiladores (III PAC 2026). `guacamaya` es un lenguaje de dominio específico (DSL) ultra simplificado: escribes una interfaz con **hondureñismos y vocabulario campesino** como `Chola`, `Cheque`, `Guacal` o `Tusa`, y un traductor en Python la convierte en un archivo HTML/CSS ejecutable en el navegador.

### Fuentes de los modismos

| Fuente | Aporte |
|--------|--------|
| Bentley, J. W. — *Diccionario campesino hondureño*, Ceiba 42(2), 2001 | palabras rurales: `tusa`, `chola`, `champa`, `guacal` |
| Amaya Amador, R. — *Prisión Verde* (1940/1974) | lenguaje bananero/campeño |
| *Anexo:Hondureñismos* — Wikipedia | hondureñismos generales |
| jerga.net, El Heraldo, stnhn.com | jerga coloquial actual |
| Membreño, A. — *Hondureñismos* (1895/1897) | vocabulario provincial clásico |

> Nota: *Blanca Olmedo* (Lucila Gamero de Medina, 1903) usa lenguaje refinado/romántico, sin modismos rurales; no aporta vocabulario para este DSL.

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
Chola "Mi App" {
    Casaca "Bienvenido a guacamaya" [macanazo=24, chainear=center]
    Cheque "Guardar" [chinola=azul, tusa=blanco, zape=guardarDatos]
    Chunche "Nombre" [jetabierta="Escriba su nombre", recio=300]
}
```

### Palabras clave (hondureñismos y campesinismos)

| Modismo | Significado real | Fuente | Genera |
|---------|------------------|--------|--------|
| `Chola "título" { ... }` | casa (rural HN) | Bentley / Wikipedia | documento HTML raíz con `<title>` |
| `Cheque "texto"` | todo bien, OK | jerga HN (del *check* inglés) | `<button>` |
| `Chunche "etiqueta"` | cosa, objeto, artilugio | Wikipedia HN | `<label>` + `<input>` |
| `Casaca "contenido"` | abrigo/casaca | jerga HN | `<p>` |
| `Visaje "src"` | mueca, gesto | Wikipedia HN | `<img>` |
| `Guacal "nombre" { ... }` | recipiente | jerga HN | `<div>` anidado |

### Atributos (campesinismos y modismos)

Se escriben entre corchetes, separados por coma: `[chinola=azul, recio=300]`

| Modismo | Significado real | Fuente | Interno | Salida CSS |
|---------|------------------|--------|---------|------------|
| `chinola` | betún para limpiar zapatos | Wikipedia HN | `color` | `color:` |
| `tusa` | hojas que envuelven la mazorca | **Bentley** | `fondo` | `background-color:` |
| `recio` | recio, firme | jerga HN | `ancho` | `width:` |
| `palancón` | alto y delgado | stnhn.com | `alto` | `height:` |
| `pata` | pie (borde) | jerga HN | `margen` | `margin:` |
| `macanazo` | montón, cantidad | jerga.net | `tamanho` | `font-size:` |
| `chainear` | limpiar, sacar brillo | Wikipedia HN | `alinear` | `text-align:` |
| `jetabierta` | despistado | Wikipedia HN | `placeholder` | atributo HTML |
| `no_funca` | no funciona | jerga HN | `alt` | atributo HTML |
| `zape` | golpe | Wikipedia HN | `click` | `onclick="fn()"` |
| `jalón` | aventón, viaje | Wikipedia HN | `fuente` | `src=` |

El parser traduce cada modismo a su nombre canónico interno (diccionario en `src/lexer.py`); el codegen solo ve los nombres canónicos.

Colores nombrados: `azul`, `rojo`, `verde`, `amarillo`, `negro`, `blanco`, `gris`, o hex `#RRGGBB`.

Comentarios: línea que inicia con `#`.

## Ejemplos

| Archivo | Contenido |
|---------|-----------|
| `examples/ejemplo1_basico.guacamaya` | título, texto, botón e input |
| `examples/ejemplo2_formulario.guacamaya` | formulario con guacales anidados |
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
| `src/lexer.py` | análisis léxico + diccionario de modismos → token/canónico |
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
│   └── lexer.py       ← lexer + diccionario de modismos
├── examples/
├── tests/
└── output/
```

## Tests

```bash
python3 -m unittest tests.test_pipeline -v
```

## Licencia

Proyecto académico — curso de Compiladores, UNAH.
