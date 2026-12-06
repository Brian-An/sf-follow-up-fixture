from greeting import greet, whisper


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_whisper():
    assert whisper("Ada") == "hello, ada..."
