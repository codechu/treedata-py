"""Tree diff and merge."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from .node import Node

DiffEntry = tuple[tuple[str, ...], str, Any]
ConflictResolver = Callable[[Node, Node], Any]


def diff(a: Node, b: Node) -> list[DiffEntry]:
    """Compare trees ``a`` and ``b`` keyed by child ``name``.

    Returns a list of ``(path, action, payload)`` where:

    - ``action == "added"`` — present in ``b`` only; payload is ``b.payload``
    - ``action == "removed"`` — present in ``a`` only; payload is ``a.payload``
    - ``action == "changed"`` — same name, different payload; payload is
      ``b.payload``

    ``path`` is the tuple of names from the comparison root.
    """
    out: list[DiffEntry] = []

    def walk(na: Node | None, nb: Node | None, path: tuple[str, ...]) -> None:
        if na is None and nb is not None:
            out.append((path, "added", nb.payload))
            for c in nb.children:
                walk(None, c, path + (c.name,))
            return
        if nb is None and na is not None:
            out.append((path, "removed", na.payload))
            for c in na.children:
                walk(c, None, path + (c.name,))
            return
        assert na is not None and nb is not None
        if na.payload != nb.payload:
            out.append((path, "changed", nb.payload))
        b_by_name = {c.name: c for c in nb.children}
        # Preserve order: a's children first (in order), then b-only ones.
        seen: set[str] = set()
        for c in na.children:
            seen.add(c.name)
            walk(c, b_by_name.get(c.name), path + (c.name,))
        for c in nb.children:
            if c.name not in seen:
                walk(None, c, path + (c.name,))

    walk(a, b, (a.name,))
    return out


def merge(a: Node, b: Node, *, conflict_resolver: ConflictResolver | None = None) -> Node:
    """Combine two trees keyed by child ``name``.

    Children with matching names recurse. Payload conflicts (same name,
    different payload) are resolved by ``conflict_resolver(node_a,
    node_b)``; the default keeps ``b``'s payload. Returns a new tree;
    inputs are not mutated.
    """

    def resolve(na: Node, nb: Node) -> Any:
        if na.payload == nb.payload:
            return na.payload
        if conflict_resolver is None:
            return nb.payload
        return conflict_resolver(na, nb)

    def walk(na: Node, nb: Node) -> Node:
        merged = Node(name=na.name, payload=resolve(na, nb))
        b_by_name = {c.name: c for c in nb.children}
        seen: set[str] = set()
        for c in na.children:
            seen.add(c.name)
            other = b_by_name.get(c.name)
            if other is None:
                merged.add(_clone(c))
            else:
                merged.add(walk(c, other))
        for c in nb.children:
            if c.name not in seen:
                merged.add(_clone(c))
        return merged

    if a.name != b.name:
        raise ValueError(f"cannot merge trees with different root names: {a.name!r} vs {b.name!r}")
    return walk(a, b)


def _clone(node: Node) -> Node:
    new = Node(name=node.name, payload=node.payload)
    for c in node.children:
        new.add(_clone(c))
    return new
