import argparse
import sys
from pathlib import Path

from src.errors import DSLException
from src.lexer import build_lexer
from src.parser import build_parser
from src.codegen import HTMLGenerator


def compilar(source: str) -> str:
    lexer = build_lexer()
    parser = build_parser()
    ast = parser.parse(source, lexer=lexer)
    if ast is None:
        raise DSLException("no se pudo construir el arbol de sintaxis")
    return HTMLGenerator().generate(ast)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="guacamaya",
        description="Compila guacamaya (DSL de layouts) a HTML/CSS",
    )
    parser.add_argument("entrada", help="archivo .guacamaya a compilar")
    parser.add_argument(
        "-o",
        "--salida",
        default=None,
        help="archivo HTML de salida (por defecto: nombre del entrada con .html)",
    )
    args = parser.parse_args(argv)

    ruta_entrada = Path(args.entrada)
    if not ruta_entrada.exists():
        print(f"error: no existe {ruta_entrada}", file=sys.stderr)
        return 1

    ruta_salida = (
        Path(args.salida)
        if args.salida
        else ruta_entrada.with_suffix(".html")
    )

    try:
        html = compilar(ruta_entrada.read_text(encoding="utf-8"))
    except DSLException as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    ruta_salida.write_text(html, encoding="utf-8")
    print(f"OK -> {ruta_salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
