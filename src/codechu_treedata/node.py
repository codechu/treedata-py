"""Generic N-ary tree node."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class Node:
    """An N-ary tree node.

    ``payload`` is opaque to the library — callers attach any object
    (size, mtime, domain record, …). ``parent`` is auto-set when a
    child is attached via :meth:`add` and cleared on :meth:`remove`.
    Constructing ``Node(..., children=[...])`` does **not** rewire
    parent pointers; use :meth:`add` for that.
    """

    name: str
    payload: Any = None
    children: list[Node] = field(default_factory=list)
    parent: Node | None = field(default=None, repr=False, compare=False)

    def add(self, child: Node) -> Node:
        """Attach ``child`` and set its ``parent`` to ``self``."""
        child.parent = self
        self.children.append(child)
        return child

    def remove(self, child: Node) -> None:
        """Detach ``child``. Raises ``ValueError`` if not a child."""
        self.children.remove(child)
        child.parent = None

    @property
    def path(self) -> list[str]:
        """Names from root to self (inclusive)."""
        out: list[str] = []
        cur: Node | None = self
        while cur is not None:
            out.append(cur.name)
            cur = cur.parent
        out.reverse()
        return out

    @property
    def depth(self) -> int:
        """Distance from root. Root has depth 0."""
        d = 0
        cur = self.parent
        while cur is not None:
            d += 1
            cur = cur.parent
        return d

    @property
    def is_leaf(self) -> bool:
        return not self.children
