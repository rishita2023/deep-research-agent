from utils_slugify import slugify


def test_lowercases_and_joins_words_with_hyphens():
    assert slugify("Hello Wonderful World") == "hello-wonderful-world"


def test_removes_punctuation():
    assert slugify("Well-known, isn't it?") == "wellknown-isnt-it"


def test_collapses_whitespace_and_handles_empty_text():
    assert slugify("  Multiple\t words\n") == "multiple-words"
    assert slugify("!!!") == ""
