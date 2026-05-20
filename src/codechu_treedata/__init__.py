"""codechu-treedata — stdlib-only N-ary tree data structures.

Generic tree primitives (no domain coupling): a :class:`Node`
dataclass plus traversal, search, mutation, serialization, diff/merge,
and a lookup index.

Public surface:

- :class:`Node` — dataclass with ``name``, ``payload``, ``children``
- :func:`dfs_pre`, :func:`dfs_post`, :func:`bfs` — traversal generators
- :func:`find`, :func:`find_all`, :func:`find_by_path` — search
- :func:`prune`, :func:`map_tree`, :func:`filter_tree` — algorithms
- :func:`to_dict`, :func:`from_dict`, :func:`to_ascii`, :func:`to_dot`,
  :func:`to_lines` — serializers
- :func:`diff`, :func:`merge` — structural diff and merge
- :class:`Index` — O(1) snapshot lookup
"""

from __future__ import annotations

from .diff import diff, merge
from .index import Index
from .mutate import filter_tree, map_tree, prune
from .node import Node
from .search import find, find_all, find_by_path
from .serialize import from_dict, to_ascii, to_dict, to_dot, to_lines
from .traverse import bfs, dfs_post, dfs_pre

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "Node",
    "Index",
    "dfs_pre",
    "dfs_post",
    "bfs",
    "find",
    "find_all",
    "find_by_path",
    "prune",
    "map_tree",
    "filter_tree",
    "to_dict",
    "from_dict",
    "to_ascii",
    "to_dot",
    "to_lines",
    "diff",
    "merge",
]
