import pytest
from pygments.lexer import default
from selenium import webdriver

from PthonSelenium.seleniumConcepts.ActionClass import action


@pytest.fixture
def setup():
    print("Before fixture method, setup method executed")
    yield
    print("After fixture method, setup method executed")


@pytest.fixture(scope="class")
def setup1():
    print("Before fixture method, setup1 method executed")
    yield
    print("After fixture method, setup1 method executed")

@pytest.fixture(scope="class")
def dataload():
    print("User profile data is being created")
    return ["Rahul","Shetty","Rahul@gmail.com"]

@pytest.fixture(params=["chrome","firefox"])
def crossbrowser(request):
    return request.param

@pytest.fixture(scope="function")
def BrowserInstance():
    driver = webdriver.Firefox()
    print("Fixture Before Method Executed")
    # time.sleep(2)
    yield driver
    driver.close()
    print("Fixture After Method Executed")


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default= "firefox", help = "browser selection"
    )

@pytest.fixture(scope="function")
def BrowserInstance_CommandLine(request):
    browser_name = request.config.getoption("browser_name")
    if browser_name=="chrome":
        driver = webdriver.Chrome()
    elif browser_name=="firefox":
        driver = webdriver.Firefox()

    print("Fixture Before Method Executed")
    # time.sleep(2)
    yield driver
    driver.close()
    print("Fixture After Method Executed")














