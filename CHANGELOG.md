# Changelog

[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) + [SemVer](https://semver.org/).

## [Unreleased]

## [0.1.0] — 2026-05-20

### Added
- `Node` dataclass with `name`, `payload`, `children`, `parent`, `path`,
  `depth`, and `is_leaf`. `add`/`remove` maintain parent pointers.
- Traversal generators: `dfs_pre`, `dfs_post`, `bfs`.
- Search helpers: `find`, `find_all`, `find_by_path`.
- Mutation algorithms: `prune` (in-place), `map_tree` and
  `filter_tree` (return new trees).
- Serializers: `to_dict` / `from_dict`, `to_ascii` (unix `tree` style),
  `to_dot` (Graphviz), `to_lines` ((depth, name) tuples).
- Structural `diff` returning `(path, action, payload)` entries and
  `merge` with an optional conflict resolver.
- `Index` — O(1) snapshot lookup keyed by a caller-supplied function
  (defaults to `node.name`).
