"""find / find_all / find_by_path."""

from __future__ import annotations

from codechu_treedata import Node, find, find_all, find_by_path


def test_find_first_match(sample_tree: Node) -> None:
    n = find(sample_tree, lambda x: x.name.startswith("a"))
    assert n is not None and n.name == "a"


def test_find_no_match(sample_tree: Node) -> None:
    assert find(sample_tree, lambda x: x.name == "missing") is None


def test_find_all(sample_tree: Node) -> None:
    matches = find_all(sample_tree, lambda x: x.name.startswith("a"))
    assert [n.name for n in matches] == ["a", "a1", "a2"]


def test_find_by_path_hit(sample_tree: Node) -> None:
    n = find_by_path(sample_tree, ["root", "a", "a2"])
    assert n is not None and n.payload == 4


def test_find_by_path_miss(sample_tree: Node) -> None:
    assert find_by_path(sample_tree, ["root", "a", "nope"]) is None
    assert find_by_path(sample_tree, ["wrong", "a"]) is None
    assert find_by_path(sample_tree, []) is None


def test_find_by_path_root_only(sample_tree: Node) -> None:
    n = find_by_path(sample_tree, ["root"])
    assert n is sample_tree
