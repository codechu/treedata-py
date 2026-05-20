"""Traversal order."""

from __future__ import annotations

from codechu_treedata import Node, bfs, dfs_post, dfs_pre


def names(it) -> list[str]:
    return [n.name for n in it]


def test_dfs_pre_order(sample_tree: Node) -> None:
    assert names(dfs_pre(sample_tree)) == ["root", "a", "a1", "a2", "b", "b1"]


def test_dfs_post_order(sample_tree: Node) -> None:
    assert names(dfs_post(sample_tree)) == ["a1", "a2", "a", "b1", "b", "root"]


def test_bfs_order(sample_tree: Node) -> None:
    assert names(bfs(sample_tree)) == ["root", "a", "b", "a1", "a2", "b1"]


def test_traversal_singleton() -> None:
    n = Node("only")
    assert names(dfs_pre(n)) == ["only"]
    assert names(dfs_post(n)) == ["only"]
    assert names(bfs(n)) == ["only"]
