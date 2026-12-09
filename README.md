# Random Word Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyPI](https://img.shields.io/pypi/v/Random-Word-Generator?label=PyPI&color=blue)](https://pypi.org/project/Random-Word-Generator/)
[![CI](https://github.com/AbhishekSalian/Random-Word-Generator/actions/workflows/ci.yml/badge.svg)](https://github.com/AbhishekSalian/Random-Word-Generator/actions/workflows/ci.yml)
[![Code Quality](https://github.com/AbhishekSalian/Random-Word-Generator/actions/workflows/code-quality.yml/badge.svg)](https://github.com/AbhishekSalian/Random-Word-Generator/actions/workflows/code-quality.yml)
[![Code Score](https://abhisheksalian.github.io/Random-Word-Generator/assets/code-score.svg)](https://github.com/AbhishekSalian/Random-Word-Generator/actions/workflows/code-quality.yml)
[![Docs](https://img.shields.io/badge/docs-GitHub%20Pages-blue)](https://abhisheksalian.github.io/Random-Word-Generator/)
![Open Source? Yes!](https://badgen.net/badge/Open%20Source%20%3F/Yes%21/blue?icon=github)
![Python3](https://img.shields.io/badge/python->=3-green.svg)
[![made-with-python](https://img.shields.io/badge/Made%20with-Python-1f425f.svg)](https://www.python.org/)
[![install](https://img.shields.io/badge/pip%20install-Random--Word--Generator-brightgreen)](https://pypi.org/project/Random-Word-Generator/)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25008671-blue)](https://doi.org/10.5281/zenodo.25008671)
[![Downloads](https://pepy.tech/badge/random-word-generator)](https://pepy.tech/project/random-word-generator)
[![Downloads](https://pepy.tech/badge/random-word-generator/month)](https://pepy.tech/project/random-word-generator)
[![Downloads](https://pepy.tech/badge/random-word-generator/week)](https://pepy.tech/project/random-word-generator)

<p align="center">
  <img src="https://raw.githubusercontent.com/AbhishekSalian/Random-Word-Generator/master/image/rwg.png" alt="Random Word Generator logo" />
</p>

## About

A lightweight, zero-dependency Python library for generating random words and synthetic text noise — useful for text data augmentation, Named Entity Recognition (NER), random tokens, and password suggestions.

📖 **Full Documentation Website:** [https://abhisheksalian.github.io/Random-Word-Generator/](https://abhisheksalian.github.io/Random-Word-Generator/)

## Installation

From PyPI:

```bash
pip install Random-Word-Generator
```

From a local clone:

```bash
pip install -e .
```

### Requirements
- **Zero external dependencies** (uses only the Python 3 standard library)
- Python `>= 3`

## API Reference

### Constructor: `RandomWord(...)`

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(
    max_word_size=10,
    constant_word_size=True,
    include_digits=False,
    special_chars=r"@_!#$%^&*()<>?/\|}{~:`",
    include_special_chars=False,
)
```

| Argument | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `max_word_size` | `int` | `10` | Maximum length of each randomly generated word (must be `>= 1`). |
| `constant_word_size` | `bool` | `True` | If `True`, every word has length `max_word_size`; if `False`, length is random in `1..max_word_size`. |
| `include_digits` | `bool` | `False` | Whether to include digits (`0-9`) in generated words. |
| `special_chars` | `str` | `r"@_!#$%^&*()<>?/\|}{~:\`"` | Special characters to sample from when `include_special_chars=True` (alphanumerics are ignored). |
| `include_special_chars` | `bool` | `False` | Whether to include characters from `special_chars` in generated words. |

### Methods

| Method | Arguments | Returns | Description |
| :--- | :--- | :--- | :--- |
| `.generate()` | None | `str` | Returns a single randomly generated word. |
| `.getList(num_of_words=5)` | `num_of_words: int = 5` | `list[str]` | Returns a list of `num_of_words` randomly generated words (or `None` if `< 1`). |
| `.stream(num_of_words=None)` | `num_of_words: int \| None = None` | `Iterator[str]` | Lazily yields random words with `O(1)` memory (`None` for an infinite stream). |

## Usage Examples

### 1. Constant word size

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(max_word_size=5)
print(rw.generate())
# e.g. 'hDsjq'
```

### 2. Variable word size

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(max_word_size=5, constant_word_size=False)
print(rw.generate())
# e.g. 'gW'
```

### 3. Including digits and special characters

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(
    max_word_size=8,
    constant_word_size=True,
    include_digits=True,
    special_chars=r"@#$%.*",
    include_special_chars=True,
)
print(rw.generate())
# e.g. 'g8sD$2*k'
```

### 4. Generating a list of random words

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(max_word_size=5, constant_word_size=False)
print(rw.getList(num_of_words=5))
# e.g. ['aDjse', 'qYt', 'kLsdf', 'yW', 'kLljs']
```

## Applications

### Machine Learning & NLP
- **Text noise injection**: Inject random noise into text datasets to test model robustness.
- **Text data augmentation**: Augment NLP and Named Entity Recognition (NER) training corpora with synthetic tokens.
- **Tokenizer & OOV benchmarking**: Test how tokenizers (BPE, WordPiece, SentencePiece) handle unseen character sequences.
- **Data anonymization / PII masking**: Replace sensitive tokens in logs with fixed-length random strings while preserving length structure.
- **Adversarial & spam-filter testing**: Simulate gibberish or obfuscated payloads to evaluate text classifiers.

### Testing & QA
- **Fuzz testing & input validation**: Generate unexpected alphanumeric and special-character strings to test parsers, regexes, and APIs.
- **Database seeding & load testing**: Populate dummy usernames, slugs, SKUs, or synthetic text columns at scale with `.getList()`.
- **UI & layout stress testing**: Generate very short or very long unbroken strings to verify text wrapping, truncation, and overflow handling.

### Developer & System Utilities
- **Random tokens & mock codes**: Generate fixed-length random strings for test fixtures, sample IDs, or mock authorization codes.
- **Password suggestion prototypes**: Combine letters, digits, and custom special characters to prototype password suggestion flows.
- **Temporary filenames & mock CAPTCHAs**: Create random suffixes for scratch files or prototype challenge-response strings.

> **Note:** `RandomWordGenerator` uses Python's `random` module and is intended for testing, prototyping, and ML/NLP workflows rather than cryptographic security (use Python's `secrets` module for production security tokens/passwords).

## Performance & Scale Benchmarks

`RandomWordGenerator` scales linearly in both time and memory with zero external dependencies. Measured on **Python 3.14 (macOS Apple Silicon, arm64)**:

### Batch Generation (`getList`)

| Words (`num_of_words`) | Settings | Time | Throughput | Peak Memory |
| :--- | :--- | :--- | :--- | :--- |
| `1,000` | `size=10`, constant | `3.90 ms` | `~256,000 words/s` | `0.06 MB` |
| `10,000` | `size=10`, constant | `36.19 ms` | `~276,000 words/s` | `0.57 MB` |
| `100,000` | `size=10`, constant | `306.53 ms` | `~326,000 words/s` | `5.63 MB` |
| `1,000,000` | `size=10`, constant | `3.35 s` | `~298,000 words/s` | `56.69 MB` |
| `100,000` | `size=10`, variable | `248.59 ms` | `~402,000 words/s` | `4.79 MB` |
| `100,000` | `size=10`, digits + special | `322.78 ms` | `~310,000 words/s` | `5.63 MB` |

### Single-Word Generation (`generate`)

| `max_word_size` | Time |
| :--- | :--- |
| `10` | `0.003 ms` |
| `1,000` | `0.15 ms` |
| `100,000` | `14.45 ms` |
| `1,000,000` | `145.26 ms` |

### Streaming at Scale (Constant Memory)

For multi-million-word datasets where holding the full list in RAM is unnecessary, use `.stream()` to yield words lazily with `O(1)` memory:

```python
from RandomWordGenerator import RandomWord

rw = RandomWord(max_word_size=10, include_digits=True)

# Finite stream of 10,000,000 words
for word in rw.stream(num_of_words=10_000_000):
    ...

# Or an infinite stream (num_of_words=None)
gen = rw.stream()
next_word = next(gen)
```

## Running Tests

```bash
pip install -e . pytest
pytest -v
```

## Author

I will be happy to connect with you!

- [LinkedIn](https://www.linkedin.com/in/abhishek-c-salian/)
- [Twitter](https://www.twitter.com/@ACSalian)

## Citation

```bibtex
@software{abhishek_c_v_salian_2026_25008671,
  author       = {Abhishek C.V. Salian},
  title        = {AbhishekSalian/Random-Word-Generator: v1.4.0},
  month        = dec,
  year         = 2026,
  publisher    = {Zenodo},
  version      = {v1.4.0},
  doi          = {10.5281/zenodo.25008671},
  url          = {https://doi.org/10.5281/zenodo.25008671},
}
```

**Any suggestions are most welcome.**
