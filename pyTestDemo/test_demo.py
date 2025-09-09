import pytest


def test_firstProgram():
    print("Hello")

@pytest.mark.smoke
def test_firstProgram1():
    print("Good Morning")