"""Greetings for the follow-up fixture."""

__all__ = ["greet", "initials"]


def greet(name: str) -> str:
    """Return a friendly greeting for the given name.

    >>> greet("Ada")
    'Hello, Ada!'
    """
    return f"Hello, {name}!"


def initials(name: str) -> str:
    """Return the uppercase first letter of each whitespace-separated word.

    >>> initials("Ada Lovelace")
    'AL'
    >>> initials("alan mathison turing")
    'AMT'
    >>> initials("  Ada   Lovelace  ")
    'AL'
    >>> initials("")
    ''
    >>> initials("   ")
    ''
    """
    return "".join(word[0].upper() for word in name.split())
