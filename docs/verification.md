# Verify biol-8 locally

Run the local checks below before requesting a merge and include the commit
and results in the pull request. Verify both [CI](../.github/workflows/ci.yml)
and [manuscript validation](../.github/workflows/manuscript-validation.yml)
on that commit. CI installs Poppler for the PDF comparisons.

Use a clean checkout of the proposed commit, Git, Python 3.12 in a virtual
environment, and Poppler's `pdftotext` (provided by `poppler-utils` on
Debian and Ubuntu). From the repository root, run

```bash
python -m pip install pytest pyyaml matplotlib
python -m pytest -q
python docs/check_delivery_formats.py
MPLBACKEND=Agg python -m docs.reproduce_inventory
python .github/scripts/check_manuscript.py
```

The delivery check compares the text in PDFs and DOCX files with their
Markdown sources and checks the corresponding copies in `ALL_FILES/`.
The practice-test regression checks also compare question numbers with the
numbers printed in the answer keys.

The inventory reads the committed Git tree at `HEAD` and produces the figure
needed by the manuscript check. Run it before checking the manuscript sources,
bibliography and local links. Resolve any failures before merging.
