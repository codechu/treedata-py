"""diff and merge."""

from __future__ import annotations

import pytest

from codechu_treedata import Node, diff, merge


def _build(a_payload: int = 1) -> Node:
    root = Node("root", a_payload)
    root.add(Node("a", 2))
    root.add(Node("b", 3))
    return root


def test_diff_detects_added() -> None:
    a = _build()
    b = _build()
    b.add(Node("c", 99))
    entries = diff(a, b)
    assert (("root", "c"), "added", 99) in entries


def test_diff_detects_removed() -> None:
    a = _build()
    a.add(Node("c", 99))
    b = _build()
    entries = diff(a, b)
    assert (("root", "c"), "removed", 99) in entries


def test_diff_detects_changed() -> None:
    a = _build(a_payload=1)
    b = _build(a_payload=2)
    entries = diff(a, b)
    assert (("root",), "changed", 2) in entries


def test_diff_identical_trees_empty() -> None:
    a = _build()
    b = _build()
    assert diff(a, b) == []


def test_merge_combines_children() -> None:
    a = _build()
    b = _build()
    b.add(Node("c", 99))
    merged = merge(a, b)
    names = sorted(c.name for c in merged.children)
    assert names == ["a", "b", "c"]


def test_merge_default_resolver_prefers_b() -> None:
    a = Node("r", 1)
    b = Node("r", 2)
    assert merge(a, b).payload == 2


def test_merge_custom_resolver() -> None:
    a = Node("r", 1)
    b = Node("r", 2)
    merged = merge(a, b, conflict_resolver=lambda na, nb: na.payload + nb.payload)
    assert merged.payload == 3


def test_merge_rejects_mismatched_roots() -> None:
    with pytest.raises(ValueError):
        merge(Node("x"), Node("y"))


def test_merge_does_not_mutate_inputs() -> None:
    a = _build()
    b = _build()
    b.add(Node("c", 99))
    merge(a, b)
    assert [c.name for c in a.children] == ["a", "b"]
    assert [c.name for c in b.children] == ["a", "b", "c"]
