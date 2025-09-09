import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/angularpractice/")
time.sleep(1)

driver.find_element(By.NAME, "name").send_keys("Prashant")
time.sleep(1)
driver.find_element(By.NAME, "email").send_keys("Prashant@gmail.com")
time.sleep(1)
driver.find_element(By.ID, "exampleInputPassword1").send_keys("12345")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR, "input[id='exampleCheck1']").click()
time.sleep(1)

driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()       #CSS Selector with ID name
time.sleep(1)


driver.find_element(By.XPATH,"//input[@type='submit']").click()
time.sleep(1)
# message=driver.find_element(By.CLASS_NAME,"alert-success").text
message=driver.find_element(By.CSS_SELECTOR,".alert.alert-success.alert-dismissible").text  #CSS Selector with class name
time.sleep(1)
print(message)

assert "Success" in message

driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("Prashant")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
