# Changelog

All notable changes to **Random-Word-Generator** are documented in this file.

## [Unreleased]

### Added
- `RandomWord.stream(num_of_words=None)` for `O(1)`-memory lazy word generation (supports both finite and infinite streams).
- Performance and scale benchmarks (`~300K–400K words/sec`, 1M words in 3.35 s) in `README.md` and the GitHub Pages documentation site.
- **Built for Scale** highlight card in the documentation site's Features section.

### Changed
- Updated Zenodo DOI (`10.5281/zenodo.25008671`) and BibTeX citation for `v1.4.0`.
- Linked the PyPI version badge in `README.md` directly to the PyPI package page.

---

## [1.4.0] - 2026-12-09

### Added
- **Documentation Website (GitHub Pages)**: Live docs at [https://abhisheksalian.github.io/Random-Word-Generator/](https://abhisheksalian.github.io/Random-Word-Generator/) featuring an interactive browser playground, one-click presets, live Python code generator, and an NLP text-noise injector demo.
- **GitHub Actions CI/CD**:
  - Cross-platform test matrix (`ubuntu-latest`, `macos-latest`, `windows-latest` × Python 3.10–3.12).
  - Automated Code Quality checks (`ruff` + `pylint`, 10.00/10) with live badges.
  - Automated GitHub Pages deployment with live Pylint Code Score SVG badge generation.
  - Automated PyPI Trusted Publishing on GitHub Release.
- **Expanded Test Suite**: 16+ unit tests covering validation, boundary lengths, character pools, deduplication, batch generation, and seeded reproducibility.

### Changed
- Rewrote `README.md` with Markdown API tables, syntax-highlighted examples, categorized applications/use cases, and live status badges.
- Raised `ValueError` (subclass of `Exception`) instead of bare `Exception` when `max_word_size < 1`.
- Aligned `setup.py` package name (`Random-Word-Generator`), fixed PyPI classifiers, and used UTF-8 encoding when reading `README.md`.

---

## [1.0.0] - 2020-12-22

- Initial public release of `Random-Word-Generator` with `RandomWord.generate()` and `RandomWord.getList(num_of_words)`.
- Zenodo archive (`10.5281/zenodo.4384164`) and PyPI releases `1.0`–`1.3`.
