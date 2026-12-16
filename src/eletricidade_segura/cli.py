"""CLI do ARA 182: demo, analisar, grafico, serve, --version."""

import json
import sys

from . import __version__
from .core import analisar, demo, formatar, grafico_svg
from .server import servir


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if not args:
        print("ARA 182 · Eletricidade Segura — circuitos básicos e prevenção de acidentes")
        print("uso: ara182 <demo|analisar <arquivo.json>|grafico <saida.svg>|serve|--version>")
        return 2
    cmd = args[0]
    try:
        if cmd in ("--version", "version"):
            print(f"ara182 {__version__}")
        elif cmd == "demo":
            sys.stdout.write(formatar(demo()))
        elif cmd == "analisar":
            if len(args) < 2:
                print("uso: ara182 analisar <arquivo.json>", file=sys.stderr)
                return 2
            with open(args[1], encoding="utf-8") as f:
                pedido = json.load(f)
            sys.stdout.write(formatar(analisar(pedido)))
        elif cmd == "grafico":
            if len(args) < 2:
                print("uso: ara182 grafico <saida.svg>", file=sys.stderr)
                return 2
            with open(args[1], "w", encoding="utf-8") as f:
                f.write(grafico_svg())
            print(f"gráfico gravado em {args[1]}")
        elif cmd == "serve":
            servir()
        else:
            print(f"comando desconhecido: {cmd}", file=sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(f"erro: {e}", file=sys.stderr)
        return 1
    return 0
