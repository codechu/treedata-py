# CLAUDE.md — codechu-treedata

Bootstrap per `codechu-org/ai/AGENTS.md` §0 before any work. Prefer
the local clone at `$org_home/codechu-org/ai/AGENTS.md` (if
`~/.config/codechu/config.toml` has `org_home` set); otherwise
WebFetch the public raw URL
<https://raw.githubusercontent.com/codechu/codechu-org/main/ai/AGENTS.md>.
This file lists only product-local overrides.

## Product-local notes

- Pure stdlib N-ary tree library. **No** external runtime dependencies.
- Public API: `Node`, `Index`, traversal (`dfs_pre`, `dfs_post`,
  `bfs`), search (`find`, `find_all`, `find_by_path`), mutation
  (`prune`, `map_tree`, `filter_tree`), serialization (`to_dict`,
  `from_dict`, `to_ascii`, `to_dot`, `to_lines`), diff/merge.
- Generic — **no domain coupling**. Nothing here should know about
  files, disks, GUIs, palettes, or any specific use case. If you need
  to add a domain-specific helper, it belongs in the consumer.
- `Node.payload` is `Any` by design; serializers must round-trip
  JSON-safe payloads losslessly via `to_dict`/`from_dict`.
- Coverage target: ≥80 % (bootstrap; will tighten as API stabilises).

## Discipline reminders (org rules apply)

- Conventional Commits, no AI signature.
- No `--no-verify`, no force push, no unapproved publish.
- See `codechu-org/ai/AGENTS.md` for the full list.
