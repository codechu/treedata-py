"""Tree serializers."""

from __future__ import annotations

from typing import Any

from .node import Node


def to_dict(node: Node) -> dict[str, Any]:
    """JSON-friendly nested dict. Parent pointers are dropped."""
    return {
        "name": node.name,
        "payload": node.payload,
        "children": [to_dict(c) for c in node.children],
    }


def from_dict(d: dict[str, Any]) -> Node:
    """Inverse of :func:`to_dict`. Rewires parent pointers."""
    node = Node(name=d["name"], payload=d.get("payload"))
    for child in d.get("children", []):
        node.add(from_dict(child))
    return node


def to_lines(node: Node) -> list[tuple[int, str]]:
    """Flat list of ``(depth, name)`` in pre-order DFS."""
    out: list[tuple[int, str]] = []

    def walk(n: Node, depth: int) -> None:
        out.append((depth, n.name))
        for c in n.children:
            walk(c, depth + 1)

    walk(node, 0)
    return out


def to_ascii(node: Node, *, prefix: str = "") -> str:
    """Pretty-print like the unix ``tree`` command.

    Example::

        root
        ├── a
        │   └── a1
        └── b
    """
    lines: list[str] = []

    def walk(n: Node, branch_prefix: str, is_root: bool) -> None:
        if is_root:
            lines.append(prefix + n.name)
        children = n.children
        for i, c in enumerate(children):
            last = i == len(children) - 1
            connector = "└── " if last else "├── "
            lines.append(prefix + branch_prefix + connector + c.name)
            extension = "    " if last else "│   "
            walk(c, branch_prefix + extension, is_root=False)

    walk(node, "", is_root=True)
    return "\n".join(lines)


def to_dot(node: Node) -> str:
    """Graphviz DOT representation. Edges use stable ``id()`` labels."""
    lines = ["digraph tree {"]
    seen: dict[int, str] = {}

    def node_id(n: Node) -> str:
        nid = id(n)
        if nid not in seen:
            seen[nid] = f"n{len(seen)}"
        return seen[nid]

    def walk(n: Node) -> None:
        nid = node_id(n)
        label = n.name.replace('"', '\\"')
        lines.append(f'  {nid} [label="{label}"];')
        for c in n.children:
            walk(c)
            lines.append(f"  {nid} -> {node_id(c)};")

    walk(node)
    lines.append("}")
    return "\n".join(lines)
