import time

import pytest
from selenium.webdriver.common.by import By

from pyTestDemo.Login_POMFile import loginpage

pytest.mark.smoke
def testE2(BrowserInstance_CommandLine):
    driver = BrowserInstance_CommandLine
    login=loginpage(driver)     #create object of loginpage with passing the driver

    driver.get("https://rahulshettyacademy.com/angularpractice/")
    time.sleep(2)

    login.login()
    # driver.find_element(By.NAME,"name").send_keys("Prashant")
    time.sleep(2)
    print("Program executed successfully")
