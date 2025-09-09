import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from PthonSelenium.seleniumConcepts.Alerts1 import alert

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)

driver.find_element(By.XPATH,"//input[@onclick='displayAlert()']").click()
time.sleep(2)
alert=driver.switch_to.alert
alert.accept()
time.sleep(2)