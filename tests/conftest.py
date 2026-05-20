"""Shared fixtures for treedata tests."""

from __future__ import annotations

import pytest

from codechu_treedata import Node


@pytest.fixture
def sample_tree() -> Node:
    """A small fixed tree::

        root (1)
        ├── a (2)
        │   ├── a1 (3)
        │   └── a2 (4)
        └── b (5)
            └── b1 (6)
    """
    root = Node("root", 1)
    a = root.add(Node("a", 2))
    a.add(Node("a1", 3))
    a.add(Node("a2", 4))
    b = root.add(Node("b", 5))
    b.add(Node("b1", 6))
    return root
