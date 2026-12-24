# Course inventory interface

Run `python -m docs.reproduce_inventory` from the root of a committed
checkout with Git and Matplotlib available. The
[manuscript runbook](../manuscript/README.md) gives the pinned environment
and headless rendering command. The [inventory script](../reproduce_inventory.py)
takes its repository root from its own location and inspects that checkout's
`HEAD`.

The script reads Git tree entries for the organized teaching directories and
`ALL_FILES/`. It counts blobs, omitting the root-level `README.md` and
`AGENTS.md` within those directories. It compares relative paths and blob
object IDs between the organized copies and the flat distribution, and checks
homework module identifiers from the tracked filenames. A mismatch in the
distribution, module coverage, or recorded totals raises an error. The script
does not open teaching payloads or include working-tree edits and untracked
files in its counts.

| Generated file | Contract |
| --- | --- |
| `output/data/course-inventory.json` | Records the inspected commit, per-directory counts, homework module identifiers, lab handout and practice exam counts, and matching distribution file count. |
| `output/figures/course-inventory.png` | Plots the committed file counts by organized source directory. |
| `output/figures/figure_registry.json` | Associates the plot with the manuscript figure label, caption, alternative text, and producer command. |

The command creates the output directories and replaces these three files. The
`output/` tree is generated and ignored by Git, so running the command from a
clean checkout leaves the working tree clean.
Git blob equality establishes byte identity within the inspected tree.
The [course documentation](../README.md) describes delivery-format review
separately.

## Delivery-format content check

Run `python docs/check_delivery_formats.py` from the repository root to verify
that each delivered PDF and DOCX matches the text of its Markdown source in
both directions, including numeric values, and that `ALL_FILES/` holds an
identical copy. The check needs `pdftotext` (poppler-utils) for PDF text
extraction. Template headers, footers, and form fields are allowlisted, as is
the content of `lab:data-table` blocks that some deliveries omit.

Run the regression tests with `python3 -m unittest discover -s tests`.
