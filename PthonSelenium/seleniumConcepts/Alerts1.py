import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)


driver.find_element(By.CSS_SELECTOR,"input[name='enter-name']").send_keys("Prashant")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#confirmbtn").click()
time.sleep(2)

alert=driver.switch_to.alert
print(alert.text)
alert.accept()
time.sleep(2)

driver.find_element(By.CSS_SELECTOR,"input[name='enter-name']").send_keys("Singh")
time.sleep(2)
driver.find_element(By.CSS_SELECTOR,"#confirmbtn").click()
print(alert.text)
time.sleep(2)
alert.dismiss()
