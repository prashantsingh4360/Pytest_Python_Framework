import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()

driver.maximize_window()
driver.get("https://rahulshettyacademy.com/angularpractice/")
time.sleep(2)


#Locators -ID, Xpath, cssSelector, Classname, name , linkText

driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.NAME, "name").send_keys("Prashant")
time.sleep(1)
driver.find_element(By.NAME, "email").send_keys("Prashant@gmail.com")
time.sleep(1)
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, "input[id='exampleCheck1']").click()
time.sleep(1)
driver.find_element(By.XPATH,"//input[@type='submit']").click()
time.sleep(1)
message=driver.find_element(By.CLASS_NAME,"alert-success").text      #grab the text of the element
time.sleep(1)
print(message)

time.sleep(2)
