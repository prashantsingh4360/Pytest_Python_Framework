import json
import time

import pytest

from pyTestDemo.Login_POMFile import loginpage

test_data_path="../testData/TestData.json"
with open(test_data_path) as f:
    test_Data=json.load(f)
    test_list=test_Data["data"]


@pytest.mark.parametrize("test_list_item",test_list)
def testE2(BrowserInstance_CommandLine,test_list_item):
    driver = BrowserInstance_CommandLine
    login=loginpage(driver)     #create object of loginpage with passing the driver

    driver.get("https://rahulshettyacademy.com/angularpractice/")
    time.sleep(2)

    login.login()
    # driver.find_element(By.NAME,"name").send_keys("Prashant")
    time.sleep(2)
    print("Program executed successfully")
    print(test_list_item["username"])
