import pytest


@pytest.mark.usefixtures("setup")
class TestExample:
    def test_fixtureMethod1(self):
        print("fixture method1 executed")

    def test_fixtureMethod2(self):
        print("fixture method2 executed")

    def test_fixtureMethod3(self):
        print("fixture method3 executed")