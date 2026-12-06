import pytest

from greeting import greet, initials


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Ada Lovelace", "AL"),
        ("alan mathison turing", "AMT"),
        ("ada", "A"),
        ("  Ada\tLovelace\n ", "AL"),
        ("", ""),
        (" \t\n", ""),
    ],
)
def test_initials(name, expected):
    assert initials(name) == expected
