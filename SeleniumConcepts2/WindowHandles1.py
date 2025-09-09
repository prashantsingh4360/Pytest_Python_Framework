
import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/windows")
time.sleep(2)

driver.find_element(By.LINK_TEXT,"Click Here").click()

windowOpen=driver.window_handles

#switch to Window2
driver.switch_to.window(windowOpen[1])
print(driver.find_element(By.TAG_NAME,"h3").text)
time.sleep(2)
#back to window1
driver.switch_to.window(windowOpen[0])
print(driver.find_element(By.TAG_NAME,"h3").text)
time.sleep(2)
driver.close()
time.sleep(2)