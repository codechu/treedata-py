"""Tree mutation algorithms."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

from .node import Node

Predicate = Callable[[Node], bool]


def prune(node: Node, predicate: Predicate) -> None:
    """Remove subtrees rooted at any node where ``predicate`` is True.

    Mutates in place. The ``node`` argument itself is never removed
    (callers can check it separately). Operates bottom-up so removal
    decisions see already-pruned descendants.
    """
    survivors: list[Node] = []
    for child in node.children:
        prune(child, predicate)
        if predicate(child):
            child.parent = None
        else:
            survivors.append(child)
    node.children = survivors


def map_tree(node: Node, fn: Callable[[Any], Any]) -> Node:
    """Return a new tree with ``payload = fn(node.payload)``.

    Shape is preserved. Original tree is not mutated. Names are
    copied verbatim.
    """
    new = Node(name=node.name, payload=fn(node.payload))
    for child in node.children:
        new.add(map_tree(child, fn))
    return new


def filter_tree(node: Node, predicate: Predicate) -> Node | None:
    """Return a new tree containing only nodes satisfying ``predicate``.

    A node is kept if ``predicate(node)`` is True **or** any descendant
    survives the filter. Returns ``None`` if the entire tree is
    filtered out. Original tree is not mutated.
    """
    new_children: list[Node] = []
    for child in node.children:
        kept = filter_tree(child, predicate)
        if kept is not None:
            new_children.append(kept)
    if predicate(node) or new_children:
        new = Node(name=node.name, payload=node.payload)
        for c in new_children:
            new.add(c)
        return new
    return None
