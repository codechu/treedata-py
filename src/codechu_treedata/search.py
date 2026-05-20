"""Tree search helpers."""

from __future__ import annotations

from collections.abc import Callable

from .node import Node
from .traverse import dfs_pre

Predicate = Callable[[Node], bool]


def find(root: Node, predicate: Predicate) -> Node | None:
    """First node (pre-order DFS) satisfying ``predicate``."""
    for n in dfs_pre(root):
        if predicate(n):
            return n
    return None


def find_all(root: Node, predicate: Predicate) -> list[Node]:
    """All nodes satisfying ``predicate``, pre-order DFS."""
    return [n for n in dfs_pre(root) if predicate(n)]


def find_by_path(root: Node, path: list[str]) -> Node | None:
    """Descend by child ``name``. ``path[0]`` must match ``root.name``.

    Returns ``None`` if any segment is missing. An empty path returns
    ``None``.
    """
    if not path or path[0] != root.name:
        return None
    cur = root
    for segment in path[1:]:
        nxt = next((c for c in cur.children if c.name == segment), None)
        if nxt is None:
            return None
        cur = nxt
    return cur
