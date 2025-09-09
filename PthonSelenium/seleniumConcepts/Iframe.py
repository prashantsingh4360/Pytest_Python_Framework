

import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://www.dream11.com/")
time.sleep(2)

driver.switch_to.frame("send-sms-iframe")

driver.find_element(By.XPATH,"//input[@id='regEmail']").send_keys("9876543210")
time.sleep(2)

driver.switch_to.default_content()
# driver.switch_to.parent_frame()

driver.find_element(By.XPATH,"(//div[text()='English'])[1]").click()
time.sleep(2)

