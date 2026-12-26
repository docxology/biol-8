# Verification — biol-8

Run from a clean checkout:

```bash
python -m pip install pytest pyyaml
python -m pytest -q
python docs/check_delivery_formats.py --help
```

`tests/test_check_delivery_formats.py` exercises the delivery-format checker; `docs/check_delivery_formats.py` compares delivered course files against their sources in both directions, including numeric values. `.github/workflows/ci.yml` runs the same pytest command on Python 3.12. The manuscript sources in `docs/manuscript/` and bibliography `references.bib` are validated by the docxology standard checker; course content is released under CC BY-NC 4.0 with publisher-licensed lecture decks excluded as documented in README and slides/README.md.
