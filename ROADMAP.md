# guacamaya — Roadmap del Proyecto #3 (DSL → HTML/CSS)

> **Curso:** Compiladores — III PAC 2026
> **Proyecto seleccionado:** *Generador de Interfaces Gráficas o HTML/CSS desde un DSL*
> **Nombre del lenguaje:** `guacamaya`
> **Fecha de presentación:** sábado 5 de diciembre de 2026 

## 1. Objetivo

Crear un **traductor en Python** que reciba un programa escrito en `guacamaya` (un lenguaje de dominio específico ultra simplificado para describir layouts visuales) y genere como salida **HTML/CSS limpio y ejecutable en el navegador**.

### Flujo general

```
archivo .guacamaya
        │
        ▼
 ┌─────────────┐   tokens    ┌─────────────┐   AST    ┌─────────────┐   HTML/CSS
 │   LEXER     │ ──────────► │   PARSER    │ ───────► │  CODEGEN   │ ───────►  salida
 │  (ply.lex)  │             │  (ply.yacc) │          │ (semántica)│
 └─────────────┘             └─────────────┘          └─────────────┘
```

1. **Análisis léxico:** el lexer convierte la cadena de caracteres en *tokens* (palabras clave, cadenas, números, símbolos).
2. **Análisis sintáctico:** el parser verifica que los tokens formen un árbol de sintaxis abstracta (AST) según la gramática.
3. **Análisis semántico + generación de código:** el codegen valida atributos (colores, medidas) y recorre el AST produciendo el HTML/CSS.

---

## 2. Entregables del enunciado

| # | Entregable | ¿Dónde queda? |
|---|------------|----------------|
| a | Detalle de tokens, patrones y lexemas | Sección del informe (ver §7.1) + `src/lexer.py` |
| b | Detalle de la gramática (reglas de producción, terminales, no terminales) | Sección del informe (ver §7.2) + `src/parser.py` |
| c | Nombre de las funciones (reglas semánticas) | Sección del informe (ver §7.3) + `src/codegen.py` |
| d | Hoja de desempeño con % de trabajo por integrante | Sección del informe (ver §7.4) |
| e | Bibliografía base | Sección del informe (ver §7.5) |

---

## 3. Estructura del proyecto

```
guacamaya/
├── ROADMAP.md              ← este archivo
├── requirements.txt        ← ply>=3.11
├── main.py                 ← CLI: python3 main.py entrada.guacamaya -o salida.html
├── src/
│   ├── __init__.py
│   ├── modismos.py         ← diccionario hondureñismos → tokens/canónicos
│   ├── errors.py           ← excepciones con línea (léxico / sintáctico / semántico)
│   ├── lexer.py            ← ply.lex: tokens, patrones, palabras reservadas
│   ├── parser.py           ← ply.yacc: reglas de producción → construye el AST
│   ├── ast.py              ← nodos del AST (dataclasses)
│   └── codegen.py          ← recorre el AST y emite HTML/CSS
├── examples/
│   ├── ejemplo1_basico.guacamaya
│   ├── ejemplo2_formulario.guacamaya
│   └── ejemplo3_layout.guacamaya
├── tests/
│   └── test_pipeline.py    ← 18 pruebas unitarias
└── output/                 ← HTML generados
```

### Cómo ejecutar

```bash
pip install -r requirements.txt
python3 main.py examples/ejemplo1_basico.guacamaya -o output/ejemplo1.html
# abrir output/ejemplo1.html en el navegador
```

---

## 4. Diseño del lenguaje `guacamaya`

El vocabulario usa **hondureñismos y campesinismos verificados** (fuentes en §7.5): Bentley *Diccionario campesino hondureño*, Amaya Amador *Prisión Verde*, Wikipedia, Membreño, jerga actual. Cada modismo se mapea a un token interno en `src/modismos.py`.

> *Blanca Olmedo* (Lucila Gamero de Medina) usa lenguaje refinado/romántico; no aporta modismos rurales al DSL.

### 4.1 Ejemplo

```
Chola "Mi App" {
    Paja "Bienvenido a guacamaya" [macanazo=24, chainear=center]
    Cheque "Guardar" [chinola=azul, tusa=blanco, zape=guardarDatos]
    Chunche "Nombre" [jetabierta="Escriba su nombre", brazada=300]
}
```

### 4.2 Vocabulario (palabras reservadas = hondureñismos/campesinismos)

| Modismo | Significado real (fuente) | Token interno | Función |
|---------|---------------------------|---------------|---------|
| `Chola` | casa, rural HN (Bentley, Wikipedia) | `VENTANA` | raíz del documento; recibe el título |
| `Cheque` | todo bien, OK (jerga HN) | `BOTON` | genera `<button>` |
| `Chunche` | cosa, objeto, artilugio (Wikipedia) | `INPUT` | genera `<label>` + `<input>` |
| `Paja` | hablar, conversación (jerga HN) | `TEXTO` | genera `<p>` |
| `Visaje` | mueca, gesto (Wikipedia) | `IMAGEN` | genera `<img>` |
| `Troja` | granero/almacén de maíz (**Bentley**) | `CONTENEDOR` | genera `<div>` anidado |

### 4.3 Atributos soportados (campesinismos → semántica)

| Modismo | Significado real (fuente) | Interno | Significado técnico | Salida CSS |
|---------|---------------------------|---------|---------------------|------------|
| `chinola` | betún para zapatos (Wikipedia) | `color` | color de texto | `color:` |
| `tusa` | hoja de la mazorca (**Bentley**) | `fondo` | color de fondo | `background-color:` |
| `brazada` | medida con brazos abiertos (**Bentley**) | `ancho` | ancho | `width:` |
| `palancón` | alto y delgado (stnhn) | `alto` | alto | `height:` |
| `pata` | pie/borde (jerga HN) | `margen` | margen | `margin:` |
| `macanazo` | montón, cantidad (jerga.net) | `tamanho` | tamaño de fuente | `font-size:` |
| `chainear` | limpiar, sacar brillo (Wikipedia) | `alinear` | alineación | `text-align:` |
| `jetabierta` | despistado (Wikipedia) | `placeholder` | texto guía del input | atributo HTML |
| `perra` | cuento, historia (Wikipedia) | `alt` | texto alternativo | atributo HTML |
| `zape` | golpe (Wikipedia) | `click` | handler de clic | `onclick="fn()"` |
| `jalón` | aventón, viaje (Wikipedia) | `fuente` | origen/URL | `src=` |

Valores de color (sin cambiar): `azul`, `rojo`, `verde`, `amarillo`, `negro`, `blanco`, `gris` + hex `#RRGGBB`.

Traducción: `p_atributo` en el parser llama a `canonico_atributo()`; el codegen solo recibe nombres canónicos (`color`, `fondo`, …).

---

## 5. Diseño formal (base del informe)

### 5.1 Tokens (análisis léxico)

| Token | Patrón (regex) | Ejemplo de lexema |
|-------|----------------|-------------------|
| `VENTANA` | palabra reservada | `Chola` |
| `BOTON` | palabra reservada | `Cheque` |
| `INPUT` | palabra reservada | `Chunche` |
| `TEXTO` | palabra reservada | `Paja` |
| `IMAGEN` | palabra reservada | `Visaje` |
| `CONTENEDOR` | palabra reservada | `Troja` |
| `CADENA` | `"([^"\\]|\\.)*"` | `"Mi App"` |
| `NUMERO` | `\d+(\.\d+)?` | `300`, `24.5` |
| `COLOR_HEX` | `\#[0-9a-fA-F]{6}` | `#0066cc` |
| `IDENT` | `[A-Za-z_áéíóúüñ…][A-Za-z0-9_áéíóúüñ…]*` | `chinola`, `palancón`, `guardarDatos` |
| `LLAVE_ABRE` / `LLAVE_CIERRA` | `\{` / `\}` | `{` `}` |
| `CORCHETE_ABRE` / `CORCHETE_CIERRA` | `\[` / `\]` | `[` `]` |
| `COMA` / `IGUAL` | `,` / `=` | `,` `=` |
| (ignorado) | espacios, tabulaciones, saltos de línea | |
| `COMMENT` | `\#[^\n]*` | `# nota` |

**Terminales:** todos los tokens anteriores.
**No terminales:** `programa`, `cuerpo`, `elemento`, `atributos`, `lista_atributos`, `resto_atributos`, `atributo`, `valor`, `empty`.

### 5.2 Gramática BNF (reglas de producción)

```
programa        → VENTANA CADENA { cuerpo }
cuerpo          → elemento cuerpo | ε
elemento        → BOTON CADENA atributos
                |  INPUT CADENA atributos
                |  TEXTO CADENA atributos
                |  IMAGEN CADENA atributos
                |  CONTENEDOR CADENA atributos { cuerpo }
atributos       → [ lista_atributos ] | ε
lista_atributos → atributo resto_atributos
resto_atributos → , lista_atributos | ε
atributo        → IDENT = valor
valor           → CADENA | NUMERO | COLOR_HEX | IDENT
```

- **Iniciales:** `programa`
- **Símbolos terminales:** los de la tabla 5.1
- **Tipo de gramática:** libre de ambigüedad en la práctica; la recursión por la derecha en `cuerpo` se maneja con la función `p_cuerpo_lista`.

### 5.3 Funciones del parser (reglas de producción → AST)

| Función | Regla |
|---------|-------|
| `p_programa` | construye `Programa` |
| `p_cuerpo_lista` / `p_cuerpo_vacio` | acumula la lista de elementos |
| `p_elemento_boton` → `p_elemento_contenedor` | crea el nodo del widget |
| `p_atributos_conjunto` / `p_atributos_vacio` | parsea `[ ... ]` |
| `p_lista_atributos` / `p_resto_atributos` | pares clave=valor |
| `p_atributo` | extrae `IDENT = valor` |
| `p_valor_*` | convierte el valor (strip de comillas, número, hex, ident) |
| `p_error` | lanza `SyntaxErrorDSL` con línea |

### 5.4 Funciones semánticas (reglas semánticas en `codegen.py`)

| Función | Responsabilidad |
|---------|-----------------|
| `HTMLGenerator.generate` | ensambla el documento HTML completo + `<style>` |
| `_render` | despacha cada nodo AST a su generador |
| `_render_boton` / `_render_input` / `_render_texto` / `_render_imagen` / `_render_contenedor` | emiten la etiqueta HTML correspondiente |
| `_css_class` | crea una clase CSS única por nodo y registra sus reglas |
| `_style_rules` | traduce atributos DSL → propiedades CSS |
| `_color` | resuelve nombre de color → hex; valida |
| `_size` | valida/normaliza medidas (`300` → `300px`, acepta `%`, `auto`, …) |
| `_extra_attr` | atributos HTML especiales (`click`, `placeholder`, `alt`) |

---

## 6. Roadmap de tareas (1 → 5 diciembre)

### Fase 0 — Lunes 1 de diciembre ✅ (hoy)

- [x] Leer el enunciado y seleccionar el Proyecto #3
- [x] Definir nombre del lenguaje (`guacamaya`) y decisiones técnicas (PLY, solo HTML/CSS)
- [x] Diseñar vocabulario, atributos y gramática (§4 y §5)
- [x] Crear boilerplate: estructura, `errors.py`, `lexer.py`, `parser.py`, `ast.py`, `codegen.py`, `main.py`
- [x] Crear 3 ejemplos `.guacamaya` y verificar que compilan a HTML
- [x] Este roadmap

### Fase 1 — Martes 2 de diciembre — Léxico y sintaxis completo

**Responsable sugerido:** 1 integrante

- [ ] Revisar/ajustar `lexer.py`: estados, comentarios, manejo de errores con columna
- [ ] Completar `parser.py`: probar casos borde (atributos vacíos, anidamiento profundo, tokens faltantes)
- [ ] Agregar más widgets si se desea (`Tabla`, `Lista`, `Checkbox`, …) — actualizar lexer + parser + codegen
- [ ] Escribir `tests/test_pipeline.py`:
  - tokens esperados para una entrada conocida
  - AST correcto
  - errores léxicos/sintácticos esperados (mensaje y línea)
- [ ] Verificar los 3 ejemplos + al menos 1 ejemplo con error intencional

### Fase 2 — Miércoles 3 de diciembre — Codegen y demo

**Responsable sugerido:** 1 integrante

- [ ] Mejorar `codegen.py`: CSS más presentable (tipografía base, espaciado, botones con hover)
- [ ] Soporte de `Contenedor` con atributos de layout (`ancho`, `alinear`, `fondo`)
- [ ] Manejo de errores semánticos claros (color inválido, medida inválida, atributo no reconocido)
- [ ] Generar un ejemplo “estrella” para la demo (formulario o galería con anidamiento)
- [ ] Abrir el HTML en navegador y capturar pantallazos para el informe
- [ ] Decidir **quién expone** (lo elige el docente) y preparar el guion de la demo

### Fase 3 — Jueves 4 de diciembre — Informe

**Responsable sugerido:** 1 integrante (redacción), todos aportan su sección

- [ ] Redactar el informe con las 5 secciones obligatorias (§7 abajo)
- [ ] Incluir tablas de tokens (5.1), gramática (5.2), funciones semánticas (5.4)
- [ ] Completar hoja de desempeño con % de trabajo real
- [ ] Revisar bibliografía (§7.5)
- [ ] Exportar a PDF y dejar listo para subir el sábado

### Fase 4 — Viernes 5 de diciembre (víspera) — Ensayo

- [ ] Ensayo completo cronometrado (objetivo: ~18 min explicación + ~7 min demo/preguntas)
- [ ] Repasar: problema → DSL → cómo funciona (lexer/parser/codegen) → demo en vivo → conclusiones
- [ ] Verificar que el código corre de punta a punta en la máquina de la presentación
- [ ] Preparar respuestas a preguntas típicas: ¿por qué PLY?, ¿qué hace cada fase?, ¿dónde está la gramática?

### Fase 5 — Sábado 5 de diciembre — Presentación 🎯

- [ ] Subir el informe en el link habilitado **ese mismo día**
- [ ] Presentación de 25 min según el horario asignado (solo grupo + docente)
- [ ] Demostración en vivo: escribir/editar un `.guacamaya` y compilarlo

---

## 7. Esquema del informe final

### 7.1 Detalle de los tokens, patrones y lexemas
Tabla 5.1 completa + captura del lexer imprimiendo tokens (hay un `__main__` en `lexer.py` que lo hace).

### 7.2 Detalle de la gramática
- No terminales, terminales, símbolo inicial (§5.2)
- Tabla de reglas de producción y función PLY que las implementa (§5.3)

### 7.3 Detalle de las funciones (reglas semánticas)
Tabla 5.4 + explicación del recorrido del AST.

### 7.4 Hoja de desempeño

| Integrante | Tareas realizadas | % de trabajo |
|------------|-------------------|--------------|
|            |                   |              |
|            |                   |              |
|            |                   |              |
| **Total**  |                   | **100 %**    |

### 7.5 Bibliografía base

1. PLY (Python Lex-Yacc) — documentación oficial: https://www.dabeaz.com/ply/
2. Beazley, D. & Jones, B. — *Python Essential Reference* (cap. sobre PLY).
3. Aho, A. V., Lam, M. S., Sethi, R., Ullman, J. D. — *Compilers: Principles, Techniques, and Tools* (Dragon Book), cap. 2–4.
4. W3C — especificación HTML: https://www.w3.org/TR/html52/
5. MDN Web Docs — CSS Reference: https://developer.mozilla.org/es/docs/Web/CSS
6. Enunciado del proyecto (Proyecto Generador de Interfaces Gráficas o HTML/CSS desde un DSL).
7. Bentley, J. W. — «Diccionario campesino hondureño», *Ceiba* 42(2):79–157, 2001. https://revistas.zamorano.edu/CEIBA/article/view/396
8. Amaya Amador, R. — *Prisión Verde* (1940; ed. 1974). Lenguaje bananero/campeño.
9. Membreño, A. de J. — *Hondureñismos: vocabulario de los provincialismos de Honduras* (1895/1897). https://es.wikipedia.org/wiki/Anexo:Hondure%C3%B1ismos
10. *Anexo:Hondureñismos* — Wikipedia. https://es.wikipedia.org/wiki/Anexo:Hondure%C3%B1ismos
11. Jerga hondureña — jerga.net. https://jerga.net/jerga-hondurena/
12. Madrid, Y. — «200 palabras y expresiones de Honduras y su significado», *El Heraldo*, 26/12/2022. https://www.elheraldo.hn/honduras/200-palabras-y-expresiones-honduras-y-su-significado-hondurenismos-AF11361212
13. «Modismos hondureños y su significado» — STN Honduras, 2021. https://stnhn.com/modismos-hondurenos-y-su-significado/
14. Gamero de Medina, L. — *Blanca Olmedo* (1903). Novela romántica hondureña (lenguaje fino; sin modismos rurales).

---

## 8. Riesgos y mitigación

| Riesgo | Mitigación |
|--------|------------|
| Poco tiempo (4 días) | El boilerplate ya compila; priorizar Fase 1→3 sin features extra |
| Ambigüedad en la gramática | Usar PLY con `write_tables=False` y probar casos borde desde el día 2 |
| El docente pide cambiar el lenguaje | Mantener el diseño en §4–5 como fuente única de verdad |
| Problemas técnicos el día D | Ensayar en la máquina del sábado; HTML de respaldo ya generado en `output/` |

---

*Boilerplate verificado el 1/12/2026: los 3 ejemplos compilan correctamente a HTML/CSS.*
