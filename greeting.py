"""Greetings for the follow-up fixture."""


def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"


def whisper(name: str) -> str:
    """Return a lowercase greeting ending with an ellipsis."""
    return f"hello, {name}...".lower()
