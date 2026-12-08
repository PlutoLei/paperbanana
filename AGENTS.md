# Paperbanana — Codex navigation

Use the relevant source files and project checks for the requested task. For Codex, graph navigation is optional: use it when callers, dependencies or change impact would materially help the investigation. A generated GitNexus block does not require graph setup, indexing, or a separate workflow for every edit.

If a graph tool is missing or its index is stale, continue with source search. Reindex only when it is needed for the authorized task and the existing tool is available; do not install tools or read Claude-controlled skill paths merely to satisfy navigation guidance. Keep user-specified tools and existing project approvals.

<!-- gitnexus:start -->
## GitNexus references (when useful)

- `gitnexus://repo/paperbanana/context`: overview and index freshness.
- `query`, `context`, `impact`, `detect_changes`: locate flows and affected symbols.
- `gitnexus://repo/paperbanana/schema`: graph schema before a custom Cypher query.

Use actual available tool descriptions and current source evidence. An index is a navigation aid, not proof that a change is correct. Read only a task-relevant installed skill; this block does not authorize accessing `.claude` directories.
<!-- gitnexus:end -->
