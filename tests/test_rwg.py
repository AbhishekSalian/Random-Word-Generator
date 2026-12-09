import random
import string

import pytest

from RandomWordGenerator import RandomWord

# --- Validation & edge cases ---

def test_negative_max_word_size_raises():
    with pytest.raises(ValueError):
        RandomWord(max_word_size=-15, constant_word_size=True)


def test_zero_max_word_size_raises():
    with pytest.raises(ValueError):
        RandomWord(max_word_size=0, constant_word_size=True)


def test_min_valid_max_word_size():
    rw_const = RandomWord(max_word_size=1, constant_word_size=True)
    word = rw_const.generate()
    assert isinstance(word, str)
    assert len(word) == 1

    rw_var = RandomWord(max_word_size=1, constant_word_size=False)
    word_var = rw_var.generate()
    assert isinstance(word_var, str)
    assert len(word_var) == 1


def test_generate_returns_none_if_max_word_size_mutated_invalid():
    rw = RandomWord(max_word_size=5)
    rw.max_word_size = 0
    assert rw.generate() is None


# --- Word length behavior ---

def test_constant_word_size_exact_length():
    rw = RandomWord(max_word_size=12, constant_word_size=True)
    words = rw.getList(num_of_words=50)
    assert all(len(w) == 12 for w in words)


def test_variable_word_size_bounds_and_variation():
    random.seed(42)
    rw = RandomWord(max_word_size=10, constant_word_size=False)
    words = rw.getList(num_of_words=100)
    lengths = {len(w) for w in words}
    assert all(1 <= len(w) <= 10 for w in words)
    assert len(lengths) > 1


def test_large_max_word_size_generation():
    rw = RandomWord(max_word_size=100000, constant_word_size=True)
    assert len(rw.generate()) == 100000


# --- Character set behavior ---

def test_default_alphabet_letters_only():
    rw = RandomWord(max_word_size=50, constant_word_size=True)
    word = rw.generate()
    allowed = set(string.ascii_letters)
    assert set(word).issubset(allowed)


def test_include_digits():
    rw = RandomWord(max_word_size=200, constant_word_size=True, include_digits=True)
    assert all(d in rw.alphabet_string for d in string.digits)
    word = rw.generate()
    allowed = set(string.ascii_letters + string.digits)
    assert set(word).issubset(allowed)


def test_include_special_chars_and_deduplication():
    rw = RandomWord(
        max_word_size=100,
        constant_word_size=True,
        special_chars="@@@###abc123$%",
        include_special_chars=True,
    )
    # Alphanumerics in special_chars should be stripped and specials deduplicated
    for ch in "@#$%":
        assert rw.alphabet_string.count(ch) == 1
    assert not any(d in rw.alphabet_string for d in string.digits)

    word = rw.generate()
    allowed = set(string.ascii_letters + "@#$%")
    assert set(word).issubset(allowed)


def test_include_special_chars_empty_or_alphanumeric_only():
    rw_empty = RandomWord(max_word_size=10, special_chars="", include_special_chars=True)
    assert set(rw_empty.generate()).issubset(set(string.ascii_letters))

    rw_alnum = RandomWord(max_word_size=10, special_chars="abcXYZ123", include_special_chars=True)
    assert set(rw_alnum.generate()).issubset(set(string.ascii_letters))


def test_digits_and_special_chars_combined():
    rw = RandomWord(
        max_word_size=100,
        constant_word_size=True,
        include_digits=True,
        special_chars="!@#",
        include_special_chars=True,
    )
    allowed = set(string.ascii_letters + string.digits + "!@#")
    assert set(rw.generate()).issubset(allowed)


# --- getList behavior ---

def test_getlist_default_count():
    rw = RandomWord(max_word_size=8)
    result = rw.getList()
    assert isinstance(result, list)
    assert len(result) == 5


def test_getlist_custom_counts():
    rw_const = RandomWord(max_word_size=100, constant_word_size=True)
    assert len(rw_const.getList(num_of_words=12)) == 12

    rw_var = RandomWord(max_word_size=100, constant_word_size=False)
    assert len(rw_var.getList(num_of_words=15)) == 15
    assert len(rw_var.getList(num_of_words=1000)) == 1000


def test_getlist_zero_and_negative_return_none():
    rw = RandomWord(max_word_size=10, constant_word_size=False)
    assert rw.getList(num_of_words=0) is None
    assert rw.getList(num_of_words=-15) is None


# --- Streaming ---

def test_stream_finite_count():
    rw = RandomWord(max_word_size=8, constant_word_size=True)
    words = list(rw.stream(num_of_words=25))
    assert len(words) == 25
    assert all(len(w) == 8 for w in words)


def test_stream_zero_and_negative_yield_empty():
    rw = RandomWord(max_word_size=8)
    assert list(rw.stream(num_of_words=0)) == []
    assert list(rw.stream(num_of_words=-5)) == []


def test_stream_infinite_with_slice():
    rw = RandomWord(max_word_size=6, include_digits=True)
    gen = rw.stream()
    sample = [next(gen) for _ in range(20)]
    assert len(sample) == 20
    assert all(len(w) == 6 for w in sample)


# --- Reproducibility ---

def test_seeded_reproducibility():
    rw = RandomWord(max_word_size=12, include_digits=True, include_special_chars=True)
    random.seed(12345)
    first = rw.getList(num_of_words=10)
    random.seed(12345)
    second = rw.getList(num_of_words=10)
    assert first == second
