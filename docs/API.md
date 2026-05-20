# API Reference — codechu-treedata 0.1.0

Complete reference for every public symbol re-exported from the
`codechu_treedata` package. Pure stdlib, Python 3.10+, zero runtime
dependencies. Generic N-ary tree primitives — no domain coupling.

| Symbol                                                                  | Kind         | Module                            |
| ----------------------------------------------------------------------- | ------------ | --------------------------------- |
| [`__version__`](#__version__)                                           | `str`        | `codechu_treedata`                |
| [`Node`](#node)                                                         | dataclass    | `codechu_treedata.node`           |
| [`Index`](#index)                                                       | class        | `codechu_treedata.index`          |
| [`dfs_pre`](#dfs_pre) / [`dfs_post`](#dfs_post) / [`bfs`](#bfs)         | function     | `codechu_treedata.traverse`       |
| [`find`](#find) / [`find_all`](#find_all) / [`find_by_path`](#find_by_path) | function | `codechu_treedata.search`         |
| [`prune`](#prune) / [`map_tree`](#map_tree) / [`filter_tree`](#filter_tree) | function | `codechu_treedata.mutate`         |
| [`to_dict`](#to_dict) / [`from_dict`](#from_dict)                       | function     | `codechu_treedata.serialize`      |
| [`to_ascii`](#to_ascii) / [`to_dot`](#to_dot) / [`to_lines`](#to_lines) | function     | `codechu_treedata.serialize`      |
| [`diff`](#diff) / [`merge`](#merge)                                     | function     | `codechu_treedata.diff`           |

---

## `__version__`

```python
__version__: str = "0.1.0"
```

---

## `Node`

```python
@dataclass
class Node:
    name: str
    payload: Any = None
    children: list[Node] = field(default_factory=list)
    parent: Node | None = field(default=None, repr=False, compare=False)
```

Mutable N-ary tree node. `payload` is opaque to the library — attach
any object (size, mtime, domain record). `parent` is excluded from
`repr` and `__eq__` so trees compare structurally without recursion
issues.

### Methods

| Method                       | Effect                                                                                                                |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `add(child) -> Node`         | Append `child`, set `child.parent = self`, return `child`.                                                            |
| `remove(child) -> None`      | Detach `child`. `ValueError` if not present.                                                                          |

### Properties

| Property      | Returns                                                       |
| ------------- | ------------------------------------------------------------- |
| `path`        | `list[str]` of names from root → self, inclusive.             |
| `depth`       | `int` distance from root (root = 0).                          |
| `is_leaf`     | `bool` — true if `children` is empty.                         |

### Notes

- Constructing `Node(..., children=[...])` **does not** rewire
  parent pointers. Use `.add()` for that, or call
  `from_dict({...})` which sets parents.
- `payload` may be any Python object, but only JSON-safe payloads
  round-trip losslessly through `to_dict` / `from_dict`.

```python
from codechu_treedata import Node
root = Node("root")
a = root.add(Node("a"))
a.add(Node("a/1"))
a.add(Node("a/2"))
root.path                      # ["root"]
a.children[0].path             # ["root", "a", "a/1"]
a.children[0].depth            # 2
```

---

## `dfs_pre`

```python
def dfs_pre(node: Node) -> Iterator[Node]: ...
```

Pre-order depth-first traversal — yields `node` before its
descendants.

## `dfs_post`

```python
def dfs_post(node: Node) -> Iterator[Node]: ...
```

Post-order DFS — yields descendants before `node`. Use for
bottom-up rollups (e.g. summing sizes).

## `bfs`

```python
def bfs(node: Node) -> Iterator[Node]: ...
```

Breadth-first traversal — yields by depth, left to right.

```python
from codechu_treedata import dfs_pre, dfs_post, bfs
[n.name for n in dfs_pre(root)]   # ["root", "a", "a/1", "a/2"]
[n.name for n in dfs_post(root)]  # ["a/1", "a/2", "a", "root"]
[n.name for n in bfs(root)]       # ["root", "a", "a/1", "a/2"]
```

---

## `find`

```python
def find(root: Node, predicate: Callable[[Node], bool]) -> Node | None: ...
```

Return the first node (pre-order DFS) for which `predicate(node)` is
truthy, or `None`.

## `find_all`

```python
def find_all(root: Node, predicate: Callable[[Node], bool]) -> list[Node]: ...
```

Return *every* matching node, in pre-order DFS order.

## `find_by_path`

```python
def find_by_path(root: Node, path: list[str]) -> Node | None: ...
```

Walk `path` from `root`, matching child names exactly. `path[0]` must
equal `root.name`. Returns `None` if any segment is missing.

```python
from codechu_treedata import find, find_by_path
find(root, lambda n: n.name == "a/1")
find_by_path(root, ["root", "a", "a/1"])
```

---

## `prune`

```python
def prune(node: Node, predicate: Callable[[Node], bool]) -> None: ...
```

Remove every descendant for which `predicate` is true. **Mutates in
place**; does not touch `node` itself. Returns `None`.

## `map_tree`

```python
def map_tree(node: Node, fn: Callable[[Any], Any]) -> Node: ...
```

Build a *new* tree with the same structure where each node's payload
is `fn(old_payload)`. Original tree is untouched.

## `filter_tree`

```python
def filter_tree(node: Node, predicate: Callable[[Node], bool]) -> Node | None: ...
```

Build a *new* tree containing only nodes for which `predicate` is
true (and their ancestors back to the root). Returns `None` if the
root itself fails the predicate.

```python
from codechu_treedata import prune, map_tree, filter_tree
prune(root, lambda n: n.is_leaf and n.payload is None)
doubled = map_tree(root, lambda p: (p or 0) * 2)
big = filter_tree(root, lambda n: (n.payload or 0) > 1_000_000)
```

---

## `to_dict`

```python
def to_dict(node: Node) -> dict[str, Any]: ...
```

Recursively serialize → `{"name", "payload", "children": [...]}`.
Round-trips through `from_dict` for JSON-safe payloads.

## `from_dict`

```python
def from_dict(d: dict[str, Any]) -> Node: ...
```

Reconstruct a tree from `to_dict`'s output. Sets `parent` pointers
correctly.

## `to_lines`

```python
def to_lines(node: Node) -> list[tuple[int, str]]: ...
```

Flatten to `[(depth, name), ...]` in pre-order. Useful as input to
custom renderers (terminal widgets, GUI tree views).

## `to_ascii`

```python
def to_ascii(node: Node, *, prefix: str = "") -> str: ...
```

Render the tree as a `tree(1)`-style ASCII diagram with branch glyphs
(`├──`, `└──`, `│`).

```python
print(to_ascii(root))
# root
# └── a
#     ├── a/1
#     └── a/2
```

## `to_dot`

```python
def to_dot(node: Node) -> str: ...
```

Emit Graphviz DOT source (`digraph { ... }`). Feed to `dot -Tpng`.

---

## `diff`

```python
def diff(a: Node, b: Node) -> list[DiffEntry]
DiffEntry = tuple[tuple[str, ...], str, Any]
```

Compare two trees keyed by child `name`. Returns a list of
`(path, action, payload)` entries:

| `action`    | Meaning                                                  | `payload`   |
| ----------- | -------------------------------------------------------- | ----------- |
| `"added"`   | Present in `b` only.                                     | `b.payload` |
| `"removed"` | Present in `a` only.                                     | `a.payload` |
| `"changed"` | Same name, different payload.                            | `b.payload` |

`path` is the tuple of names from the comparison root. Ordering: `a`'s
children first (in their order), then any `b`-only additions.

## `merge`

```python
def merge(
    a: Node,
    b: Node,
    *,
    conflict_resolver: Callable[[Node, Node], Any] | None = None,
) -> Node: ...
```

Combine two trees keyed by child `name`. Matching names recurse;
payload conflicts call `conflict_resolver(a_node, b_node)` and use
its return value. Without a resolver, `b`'s payload wins.

```python
from codechu_treedata import diff, merge
changes = diff(old, new)
combined = merge(old, new, conflict_resolver=lambda a, b: max(a.payload, b.payload))
```

---

## `Index`

```python
class Index:
    def __init__(
        self,
        root: Node,
        key: Callable[[Node], object] = lambda n: n.name,
    ) -> None: ...
    def get(self, key: object) -> Node | None: ...
    def __contains__(self, key: object) -> bool: ...
    def __len__(self) -> int: ...
```

O(1) lookup over a tree. The index is a **snapshot** — mutating the
tree (add / remove / rename) does not update it. Rebuild after
structural changes.

If multiple nodes share the same key, the last one visited
(pre-order DFS) wins. Pass a unique key function (e.g. `lambda n:
tuple(n.path)`) to disambiguate.

```python
from codechu_treedata import Index
idx = Index(root)
idx.get("a/1")           # the Node, or None
"a/2" in idx             # True
len(idx)                 # number of unique keys
```

---

## Edge cases

- **Cycles**: `Node` has a `parent` pointer; the public constructors
  cannot create cycles, but a caller assigning `node.parent` by hand
  *can*. Traversal does not detect cycles.
- **Payload equality in `diff`**: uses `!=`. Provide `__eq__` on
  custom payload types if you need structural comparison.
- **`from_dict` strictness**: missing `"children"` key defaults to
  empty list; missing `"name"` raises `KeyError`.
