# Changelog

## [Unreleased]

## [2026.12.30] (planned)

- Use calendar versions for development. Keep the course term and the
  [1.0.0 release record](docs/releases/v1.0.0.md) unchanged.
- Correct the CodeMeta license to match [LICENSE](LICENSE) and the citation.

- Matched the numbering in the Markdown and PDF answer keys for Practice
  Tests 03 and 04 to questions 18–26, including the copies in `ALL_FILES/`.
- Install Poppler in CI so PDF delivery tests run on hosted Ubuntu runners.
- Documented how to reproduce the CI and manuscript checks locally.

## [1.0.0] - 2026-12-24

Initial repository-standard compliance release and aligned package version; the dated entries below record course-resource maintenance history.

## 2026-12-24

- Updated the Spring 2026 syllabus module list to the 17-module sequence used by
  the schedule and homework, and regenerated its PDF and DOCX deliveries.
- Rebuilt `practice_tests/practice-test-02_key.md` for the 32-question Modules
  5-6 practice test and regenerated its PDF.
- Extended [docs/check_delivery_formats.py](docs/check_delivery_formats.py) to
  compare delivered text against sources in both directions, including numeric
  values, with a regression test suite in `tests/`.
- Added a `.gitignore` rule for generated `output/` files and aligned the
  inventory documentation.
- Corrected the `ALL_FILES/` and `practice_tests/` maintenance guides to match
  the current repository layout and verification scripts.

## 2026-12-23

- Resolved B8-001 by removing the obsolete README file-count backlog entry. The
  [course-resource manuscript](docs/manuscript/README.md) is the current
  measured inventory.
- Removed publisher-licensed McGraw Hill lecture decks from `slides/` and
  `ALL_FILES/`, and documented the exclusion from CC BY-NC 4.0 in
  [README.md](README.md), [docs/README.md](docs/README.md), and
  [slides/README.md](slides/README.md).
- Corrected lab numbering in [course/Schedule.md](course/Schedule.md) and
  regenerated its PDF and DOCX deliveries.
- Regenerated `labs/lab-16_exam-03-review.pdf` from its current Markdown source
  and added [docs/check_delivery_formats.py](docs/check_delivery_formats.py) to
  verify delivered formats against their sources.
