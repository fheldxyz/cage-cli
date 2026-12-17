# cage-cli

![Six cubic cages in increasing girth order: K₄, K₃,₃, Petersen, Heawood, McGee, and Tutte–Coxeter](assets/cages.svg)

Explore small graph-theoretic cages from Python or the command line.
A **(k, g)-cage** is a simple connected graph with the fewest possible
vertices among graphs where every vertex has degree k and the shortest
cycle has length g.

The catalogue contains the six cubic cages of girth 3 through 8.
It constructs known graphs and does not search for new cages.

## Install

Requires Python 3.10 or later. There are no runtime dependencies.
From the project directory, run `python -m pip install .` in a virtual
environment. After publication on PyPI, use `python -m pip install cage-cli`.

## Command line

```sh
cage-cli list
cage-cli show petersen
cage-cli show heawood --format edges > heawood.txt
cage-cli show mcgee --format json > mcgee.json
cage-cli show tutte-coxeter --format dot > tutte.dot
```

You can also use `python -m cage_cli` in place of `cage-cli`.
Names are case-insensitive. Vertices are numbered from zero.
For example, `cage-cli show k4` prints each vertex followed by its neighbors.

```text
0: 1 2 3
1: 0 2 3
2: 0 1 3
3: 0 1 2
```

The `edges` format prints one space-separated pair per line, smaller vertex
first. JSON includes `name`, `degree`, `girth`, `order` and an array of
`edges`. DOT files can be rendered with Graphviz using
`dot -Tsvg tutte.dot -o tutte.svg`.

## Python

```python
from cage_cli import get_cage, list_cages

graph = get_cage("petersen")
assert (graph.degree, graph.girth, graph.order) == (3, 5, 10)
assert graph.adjacency[0] == (1, 4, 5)
assert len(graph.edges) == 15

for cage in list_cages():
    print(cage.name, cage.order)
```

The catalogue returns immutable graphs. Unknown names raise `ValueError`.
To use NetworkX, install it separately and pass `graph.edges` to `nx.Graph`.

## Catalogue

| Name | Graph | Girth | Vertices |
| --- | --- | ---: | ---: |
| k4 | Complete graph K₄ | 3 | 4 |
| k3-3 | Complete bipartite graph K₃,₃ | 4 | 6 |
| petersen | Petersen | 5 | 10 |
| heawood | Heawood | 6 | 14 |
| mcgee | McGee | 7 | 24 |
| tutte-coxeter | Tutte–Coxeter | 8 | 30 |

See MathWorld for [known minimum orders](https://mathworld.wolfram.com/CageGraph.html)
and the LCF constructions of the [Heawood](https://mathworld.wolfram.com/HeawoodGraph.html),
[McGee](https://mathworld.wolfram.com/McGeeGraph.html) and
[Tutte–Coxeter](https://mathworld.wolfram.com/Tutte8-Cage.html) graphs.

## Development

In a virtual environment, run the following from the repository root.

```sh
python -m pip install -e . build ruff
python -m unittest discover -v
ruff check .
ruff format --check .
python -m build
```

Tests check connectivity, simplicity, regularity, published vertex counts
and shortest cycles. Minimality relies on the published results.
