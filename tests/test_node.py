"""Node invariants."""

from __future__ import annotations

import pytest

from codechu_treedata import Node


def test_add_sets_parent() -> None:
    root = Node("r")
    child = Node("c")
    root.add(child)
    assert child.parent is root
    assert child in root.children


def test_remove_clears_parent() -> None:
    root = Node("r")
    child = Node("c")
    root.add(child)
    root.remove(child)
    assert child.parent is None
    assert child not in root.children


def test_remove_nonchild_raises() -> None:
    root = Node("r")
    stray = Node("s")
    with pytest.raises(ValueError):
        root.remove(stray)


def test_path_from_root(sample_tree: Node) -> None:
    a1 = sample_tree.children[0].children[0]
    assert a1.path == ["root", "a", "a1"]
    assert sample_tree.path == ["root"]


def test_depth(sample_tree: Node) -> None:
    a1 = sample_tree.children[0].children[0]
    assert sample_tree.depth == 0
    assert sample_tree.children[0].depth == 1
    assert a1.depth == 2


def test_is_leaf(sample_tree: Node) -> None:
    a1 = sample_tree.children[0].children[0]
    assert a1.is_leaf
    assert not sample_tree.is_leaf
