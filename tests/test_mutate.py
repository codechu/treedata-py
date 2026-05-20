"""prune / map_tree / filter_tree."""

from __future__ import annotations

from codechu_treedata import Node, dfs_pre, filter_tree, map_tree, prune


def test_prune_removes_matching_subtrees(sample_tree: Node) -> None:
    prune(sample_tree, lambda n: n.name == "a")
    remaining = [n.name for n in dfs_pre(sample_tree)]
    assert remaining == ["root", "b", "b1"]


def test_prune_keeps_others(sample_tree: Node) -> None:
    prune(sample_tree, lambda n: n.name == "a2")
    remaining = [n.name for n in dfs_pre(sample_tree)]
    assert remaining == ["root", "a", "a1", "b", "b1"]


def test_prune_detaches_parent_pointer() -> None:
    root = Node("r")
    doomed = root.add(Node("d"))
    prune(root, lambda n: n.name == "d")
    assert doomed.parent is None


def test_map_tree_preserves_shape(sample_tree: Node) -> None:
    mapped = map_tree(sample_tree, lambda p: p * 10)
    assert [n.name for n in dfs_pre(mapped)] == [n.name for n in dfs_pre(sample_tree)]
    assert mapped.children[0].children[0].payload == 30


def test_map_tree_does_not_mutate_original(sample_tree: Node) -> None:
    map_tree(sample_tree, lambda p: p * 10)
    assert sample_tree.payload == 1


def test_map_tree_rewires_parents(sample_tree: Node) -> None:
    mapped = map_tree(sample_tree, lambda p: p)
    a1 = mapped.children[0].children[0]
    assert a1.parent is mapped.children[0]


def test_filter_tree_keeps_ancestors(sample_tree: Node) -> None:
    # Keep only "a1"; "a" and "root" survive as ancestors.
    result = filter_tree(sample_tree, lambda n: n.name == "a1")
    assert result is not None
    names = [n.name for n in dfs_pre(result)]
    assert names == ["root", "a", "a1"]


def test_filter_tree_all_filtered_returns_none() -> None:
    root = Node("r")
    root.add(Node("c"))
    assert filter_tree(root, lambda n: False) is None
