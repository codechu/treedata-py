"""Tree traversal generators."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator

from .node import Node


def dfs_pre(node: Node) -> Iterator[Node]:
    """Depth-first pre-order: parent before children, left-to-right."""
    yield node
    for child in node.children:
        yield from dfs_pre(child)


def dfs_post(node: Node) -> Iterator[Node]:
    """Depth-first post-order: children before parent."""
    for child in node.children:
        yield from dfs_post(child)
    yield node


def bfs(node: Node) -> Iterator[Node]:
    """Breadth-first level-order."""
    q: deque[Node] = deque([node])
    while q:
        cur = q.popleft()
        yield cur
        q.extend(cur.children)
