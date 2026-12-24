# Agent guide — biol-8 `ALL_FILES/`

## Role

Flat distribution of the repository's teaching materials — Markdown, PDF,
DOCX, and dashboard HTML — in a single directory for bulk download into an
LMS. The by-type directories at the repository root (`course/`, `labs/`,
`homework/`, `practice_tests/`, `module_keys/`, `dashboards/`) hold the same
files and are where edits belong. Publisher-licensed lecture decks are
excluded from the mirror; `slides/` contains only a note explaining the
exclusion.

## Keeping copies in sync

When a source file changes, regenerate its delivery formats in the owning
directory and copy the result here. Verify byte identity and delivered
content with:

```sh
python3 docs/check_delivery_formats.py
```

## Related

- [../docs/AGENTS.md](../docs/AGENTS.md) — documentation maintenance
- [../README.md](../README.md) — repository overview and links
- [../docs/README.md](../docs/README.md) — course guide and format table
- [../slides/README.md](../slides/README.md) — lecture-slide exclusion note
