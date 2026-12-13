from app import greet, shout


def test_greet():
    assert greet("Ada") == "Hello, Ada!"


def test_shout():
    assert shout("hi") == "HI!"


def test_shout_empty():
    assert shout("") == "!"
