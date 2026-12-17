"""Constructions for the cubic cages of girth three through eight."""

from collections.abc import Iterable
from dataclasses import dataclass
from itertools import combinations, product


@dataclass(frozen=True, slots=True)
class Cage:
    """An undirected graph with vertices numbered from zero."""

    name: str
    girth: int
    adjacency: tuple[tuple[int, ...], ...]

    @property
    def order(self) -> int:
        """Number of vertices."""
        return len(self.adjacency)

    @property
    def degree(self) -> int:
        """Common degree of all vertices."""
        return len(self.adjacency[0])

    @property
    def edges(self) -> tuple[tuple[int, int], ...]:
        """Each edge once, smaller endpoint first, in lexicographic order."""
        return tuple(
            (u, v) for u, row in enumerate(self.adjacency) for v in row if u < v
        )


def _build(name: str, girth: int, order: int, edges: Iterable[tuple[int, int]]) -> Cage:
    rows: list[set[int]] = [set() for _ in range(order)]
    for u, v in edges:
        rows[u].add(v)
        rows[v].add(u)
    return Cage(name, girth, tuple(tuple(sorted(row)) for row in rows))


def _petersen() -> Cage:
    # Outer pentagon, inner pentagram and five spokes.
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges.extend((5 + i, 5 + (i + 2) % 5) for i in range(5))
    edges.extend((i, i + 5) for i in range(5))
    return _build("petersen", 5, 10, edges)


def _lcf(name: str, girth: int, shifts: tuple[int, ...], repeats: int) -> Cage:
    """Add chords to a Hamiltonian cycle using LCF notation."""
    order = len(shifts) * repeats
    edges = [(i, (i + 1) % order) for i in range(order)]
    for i, shift in enumerate(shifts * repeats):
        edges.append((i, (i + shift) % order))
    return _build(name, girth, order, edges)


_CAGES = (
    _build("k4", 3, 4, combinations(range(4), 2)),
    _build("k3-3", 4, 6, product(range(3), range(3, 6))),
    _petersen(),
    _lcf("heawood", 6, (5, -5), 7),
    _lcf("mcgee", 7, (-12, 7, -7), 8),
    _lcf("tutte-coxeter", 8, (-13, -9, 7, -7, 9, 13), 5),
)


def list_cages() -> tuple[Cage, ...]:
    """Return all catalogue entries in increasing girth order."""
    return _CAGES


def get_cage(name: str) -> Cage:
    """Look up a case-insensitive catalogue name or raise ValueError."""
    key = name.strip().casefold()
    for cage in _CAGES:
        if cage.name == key:
            return cage
    names = ", ".join(cage.name for cage in _CAGES)
    raise ValueError(f"Unknown cage {name!r}. Choose from {names}.")
