import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)

radioButtons=driver.find_elements(By.CSS_SELECTOR,".radioButton")
radioButtons[2].click()
assert radioButtons[2].is_selected()
time.sleep(2)