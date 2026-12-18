"""CLI: demo | assess <file.json> | grafico [out.svg] | serve | --version"""
import json
import os
import sys
from . import __version__
from .core import assess, demo, format_demo, grafico_svg
from .server import PORT, serve


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    cmd = argv[0] if argv else "demo"
    try:
        if cmd in ("--version", "version"):
            print(f"ara1498 {__version__}")
        elif cmd == "demo":
            sys.stdout.write(format_demo(demo()))
        elif cmd == "assess":
            if len(argv) < 2:
                print("usage: ara1498 assess <case.json>", file=sys.stderr)
                return 2
            with open(argv[1], encoding="utf-8") as f:
                print(json.dumps(assess(json.load(f)), indent=2, ensure_ascii=False))
        elif cmd == "grafico":
            svg = grafico_svg()
            if len(argv) > 1:
                with open(argv[1], "w", encoding="utf-8") as f:
                    f.write(svg)
            else:
                sys.stdout.write(svg)
        elif cmd == "serve":
            serve(int(os.environ.get("PORT", PORT)))
        else:
            print(f"unknown command: {cmd}", file=sys.stderr)
            return 2
    except (ValueError, OSError) as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0
