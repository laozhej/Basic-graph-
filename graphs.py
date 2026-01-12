from __future__ import annotations
from typing import Any


class _Vertex:
    """A vertex in an undirected graph.

    Instance Attributes:
        - item: The data stored in this vertex.
        - neighbours: The vertices adjacent to this vertex.

    Representation Invariants:
        - self not in self.neighbours
        - all(self in u.neighbours for u in self.neighbours)
    """
    item: Any
    neighbours: set[_Vertex]

    def __init__(self, item: Any) -> None:
        """Initialize a new vertex with the given item and no neighbours."""
        self.item = item
        self.neighbours = set()

    def check_connected(self, target_item: Any, visited: set[_Vertex]) -> bool:
        """Return whether this vertex is connected to a vertex with item == target_item,
        without visiting any vertex in visited.

        Preconditions:
            - self not in visited
        """
        if self.item == target_item:
            return True

        visited.add(self)
        for u in self.neighbours:
            if u not in visited and u.check_connected(target_item, visited):
                return True

        return False


class Graph:
    """An undirected graph.

    Representation Invariants:
        - all(item == self._vertices[item].item for item in self._vertices)
    """
    _vertices: dict[Any, _Vertex]

    def __init__(self) -> None:
        """Initialize an empty graph (no vertices or edges)."""
        self._vertices = {}

    def add_vertex(self, item: Any) -> None:
        """Add a vertex with the given item.

        Does nothing if the vertex already exists.
        """
        if item not in self._vertices:
            self._vertices[item] = _Vertex(item)

    def add_edge(self, item1: Any, item2: Any) -> None:
        """Add an undirected edge between item1 and item2.

        Raise ValueError if item1 or item2 do not exist as vertices.

        Preconditions:
            - item1 != item2
        """
        if item1 not in self._vertices or item2 not in self._vertices:
            raise ValueError("Both items must already be vertices in the graph.")

        v1 = self._vertices[item1]
        v2 = self._vertices[item2]

        v1.neighbours.add(v2)
        v2.neighbours.add(v1)

    def adjacent(self, item1: Any, item2: Any) -> bool:
        """Return whether item1 and item2 are adjacent vertices in this graph.

        Return False if item1 or item2 do not appear as vertices in this graph.
        """
        if item1 not in self._vertices or item2 not in self._vertices:
            return False

        v1 = self._vertices[item1]
        # Since neighbours is a set of _Vertex, we can check membership by identity
        return self._vertices[item2] in v1.neighbours

    def get_neighbours(self, item: Any) -> set[Any]:
        """Return the neighbour *items* of the given vertex item.

        Raise ValueError if item does not appear as a vertex in this graph.
        """
        if item not in self._vertices:
            raise ValueError("Item does not appear as a vertex in this graph.")

        v = self._vertices[item]
        return {u.item for u in v.neighbours}

    def connected(self, item1: Any, item2: Any) -> bool:
        """Return whether item1 and item2 are connected by a path in this graph.

        Return False if item1 or item2 do not appear as vertices in this graph.
        """
        if item1 not in self._vertices or item2 not in self._vertices:
            return False

        start = self._vertices[item1]
        return start.check_connected(item2, set())
