import pytest


@pytest.mark.smoke
@pytest.mark.skip
def test_firstProgram3():
    msg="Hello"
    assert msg == "Hi, Msg should match"

@pytest.mark.xfail
def test_firstProgram4():
    print("Good Morning Xfail method")
    msg = "Hello"
    assert msg == "Hi, Msg should match"