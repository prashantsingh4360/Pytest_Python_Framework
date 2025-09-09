
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")


driver.find_element(By.XPATH,"//input[@onclick='displayAlert()']").click()

alert=driver.switch_to.alert
alert.accept()
