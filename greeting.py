"""Greetings for the follow-up fixture."""


def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"


def initials(name: str) -> str:
    """Return the uppercase first letter of each whitespace-separated word."""
    return "".join(word[0].upper() for word in name.split())
