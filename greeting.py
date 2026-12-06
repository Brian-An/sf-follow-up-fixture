"""Greetings for the follow-up fixture."""

__all__ = ["greet", "title_name"]


def greet(name: str) -> str:
    return f"Hello, {name}!"


def title_name(name: str) -> str:
    return name.title()
