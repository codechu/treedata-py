"""Serializers."""

from __future__ import annotations

from codechu_treedata import (
    Node,
    from_dict,
    to_ascii,
    to_dict,
    to_dot,
    to_lines,
)


def test_to_dict_and_back_roundtrip(sample_tree: Node) -> None:
    d = to_dict(sample_tree)
    rebuilt = from_dict(d)
    assert to_dict(rebuilt) == d
    # Parent pointers wired up on reconstruction.
    assert rebuilt.children[0].parent is rebuilt


def test_to_ascii(sample_tree: Node) -> None:
    expected = "\n".join(
        [
            "root",
            "├── a",
            "│   ├── a1",
            "│   └── a2",
            "└── b",
            "    └── b1",
        ]
    )
    assert to_ascii(sample_tree) == expected


def test_to_ascii_single_node() -> None:
    assert to_ascii(Node("only")) == "only"


def test_to_lines(sample_tree: Node) -> None:
    assert to_lines(sample_tree) == [
        (0, "root"),
        (1, "a"),
        (2, "a1"),
        (2, "a2"),
        (1, "b"),
        (2, "b1"),
    ]


def test_to_dot_contains_nodes_and_edges(sample_tree: Node) -> None:
    dot = to_dot(sample_tree)
    assert dot.startswith("digraph tree {")
    assert dot.rstrip().endswith("}")
    assert 'label="root"' in dot
    assert 'label="a1"' in dot
    # 5 edges for 6 nodes.
    assert dot.count(" -> ") == 5


def test_to_dot_escapes_quotes() -> None:
    n = Node('weird "name"')
    assert '\\"name\\"' in to_dot(n)
