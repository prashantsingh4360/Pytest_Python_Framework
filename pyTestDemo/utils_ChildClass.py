import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from pyTestDemo.utils_BaseClass import utilsBaseClass


class child(utilsBaseClass):
    driver = webdriver.Chrome()
    super.__init__(driver)
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    time.sleep(2)
    driver.find_element(By.NAME,"name").send_keys("Prashant2")
    time.sleep(2)
    print("Program executed successfully22")
    # print(driver.title)
    # print(utilsBaseClass.getTitle())