"""Command-line interface for cage-cli."""

import argparse
import json
from collections.abc import Sequence

from .catalogue import Cage, get_cage, list_cages


def _render(cage: Cage, fmt: str) -> str:
    if fmt == "json":
        return json.dumps(
            {
                "name": cage.name,
                "degree": cage.degree,
                "girth": cage.girth,
                "order": cage.order,
                "edges": cage.edges,
            }
        )
    if fmt == "dot":
        body = "\n".join(f"  {u} -- {v};" for u, v in cage.edges)
        return f'graph "{cage.name}" {{\n{body}\n}}'
    if fmt == "edges":
        return "\n".join(f"{u} {v}" for u, v in cage.edges)
    return "\n".join(
        f"{u}: {' '.join(map(str, row))}" for u, row in enumerate(cage.adjacency)
    )


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="cage-cli", description="Explore graph-theoretic cages."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="List available cages and their parameters")
    show = commands.add_parser("show", help="Print one graph to standard output")
    show.add_argument("name", help="Catalogue name, e.g. petersen")
    show.add_argument(
        "-f",
        "--format",
        choices=("adjacency", "edges", "json", "dot"),
        default="adjacency",
        help="Output format (default: adjacency)",
    )
    args = parser.parse_args(argv)
    if args.command == "list":
        print("NAME           DEGREE  GIRTH  VERTICES  EDGES")
        for cage in list_cages():
            print(
                f"{cage.name:<14} {cage.degree:6} {cage.girth:6} {cage.order:9} {len(cage.edges):6}"
            )
        return
    try:
        graph = get_cage(args.name)
    except ValueError as exc:
        show.error(str(exc))
    print(_render(graph, args.format))


if __name__ == "__main__":
    main()
