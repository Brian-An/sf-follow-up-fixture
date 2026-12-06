from greeting import greet, title_name


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_title_name():
    assert title_name("aDA loveLACE") == "Ada Lovelace"
