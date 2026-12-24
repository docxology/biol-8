# Technical documentation: BIOL-8 `practice_tests/`

## Role

Practice tests and answer keys. Each `practice-test-NN.md` and
`practice-test-NN_key.md` is the Markdown source for the matching PDF in this
directory. There is no batch renderer or `PUBLISHED/` tree in this
repository; when a source file changes, regenerate its PDF manually from the
same text and copy the refreshed PDF into `ALL_FILES/`.

## Files on disk

`practice-test-01` through `practice-test-12` (each with a `_key` file). **Module and exam scope** for each file is given in that file’s title and instructions—do not assume scope from the number alone (authoring has evolved by term).

## Verification

Run `python3 docs/check_delivery_formats.py` from the repository root to
check that each PDF contains the current Markdown text and that `ALL_FILES/`
holds an identical copy. The check requires `pdftotext` (poppler-utils).

## Related

- [../docs/AGENTS.md](../docs/AGENTS.md) — documentation maintenance
- [../README.md](../README.md) — repository overview and links
- [../docs/README.md](../docs/README.md) — course guide and format table
