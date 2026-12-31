# Versioning and releases

The [changelog](../../CHANGELOG.md) records **2026.12.30** as the planned
development version. It dates the repository revision. The course term
remains Spring 2026. [Release 1.0.0](../releases/v1.0.0.md) retains its
original date of December 24, 2026.

## Prepare an update

1. Use `YYYY.MM.DD` for the first development version on a date. Append
   `.1`, `.2` and so on for further revisions that day.
2. Match the version in `pyproject.toml`, `CITATION.cff`, `codemeta.json`,
   `docs/manuscript/config.yaml` and a planned changelog heading.
3. Omit `date-released` until publication. Follow the [verification steps](../verification.md)
   on the proposed commit to check the course deliveries and rebuild the inventory.

## Publish a release

Record the actual publication date in the citation and changelog. Add a
release note under `docs/releases/` with the same date. Tag only with
maintainer authorization. Preserve earlier tags, dates and identifiers.
