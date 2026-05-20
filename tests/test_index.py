"""Index lookup."""

from __future__ import annotations

import time

from codechu_treedata import Index, Node, dfs_pre


def test_index_lookup_by_name(sample_tree: Node) -> None:
    idx = Index(sample_tree)
    n = idx.get("a1")
    assert n is not None and n.payload == 3


def test_index_miss(sample_tree: Node) -> None:
    idx = Index(sample_tree)
    assert idx.get("missing") is None


def test_index_custom_key(sample_tree: Node) -> None:
    idx = Index(sample_tree, key=lambda n: n.payload)
    assert idx.get(4).name == "a2"


def test_index_contains_and_len(sample_tree: Node) -> None:
    idx = Index(sample_tree)
    assert "root" in idx
    assert "ghost" not in idx
    assert len(idx) == 6


def test_index_is_snapshot_not_auto_updated(sample_tree: Node) -> None:
    idx = Index(sample_tree)
    sample_tree.add(Node("new", 0))
    # Mutations after the snapshot are invisible.
    assert idx.get("new") is None


def test_index_faster_than_linear_scan() -> None:
    root = Node("root")
    for i in range(10_000):
        root.add(Node(f"n{i}", i))
    target = "n9999"

    t0 = time.perf_counter()
    found_linear = None
    for n in dfs_pre(root):
        if n.name == target:
            found_linear = n
            break
    t_linear = time.perf_counter() - t0

    idx = Index(root)
    t0 = time.perf_counter()
    found_index = idx.get(target)
    t_index = time.perf_counter() - t0

    assert found_linear is not None
    assert found_index is found_linear
    # Index lookup should be dramatically faster on a 10k-node tree.
    # Use a generous margin to avoid CI flakiness.
    assert t_index < t_linear
