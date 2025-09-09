import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/client")

# driver.find_element(By.LINK_TEXT,"Forgot password?").click()    #LinkText
driver.find_element(By.PARTIAL_LINK_TEXT,"Forgot").click()    #PARTIAL_LINK_TEXT
time.sleep(2)
driver.close()