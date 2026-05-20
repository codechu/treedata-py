"""O(1) lookup index over a tree.

The index is a **snapshot**. Mutating the underlying tree (adding,
removing, or renaming nodes) does not update the index — callers
rebuild it after structural changes. If multiple nodes share the same
key, the last one visited (pre-order DFS) wins; pass a unique key
function to avoid collisions.
"""

from __future__ import annotations

from collections.abc import Callable

from .node import Node
from .traverse import dfs_pre


class Index:
    """Build a ``dict[key, Node]`` for fast lookup.

    >>> idx = Index(root)              # default keys by name
    >>> idx.get("some-name")
    """

    def __init__(self, root: Node, key: Callable[[Node], object] = lambda n: n.name) -> None:
        self._map: dict[object, Node] = {}
        for n in dfs_pre(root):
            self._map[key(n)] = n

    def get(self, key: object) -> Node | None:
        return self._map.get(key)

    def __contains__(self, key: object) -> bool:
        return key in self._map

    def __len__(self) -> int:
        return len(self._map)
