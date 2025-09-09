import pytest


@pytest.mark.usefixtures("dataload")
class TestExample1:
    def test_fixtureMethod1(self,dataload):
        print(dataload)
        print(dataload[0])
        print(dataload[1])
        print(dataload[2])