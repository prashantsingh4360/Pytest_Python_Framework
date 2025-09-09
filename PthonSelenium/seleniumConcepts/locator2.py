import time

from pycparser.ply.yacc import traverse
from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/client")
time.sleep(1)

# driver.find_element(By.LINK_TEXT, "Forgot password?").click()   #Linktext
driver.find_element(By.PARTIAL_LINK_TEXT, "Forgot pass").click()   #Linktext
time.sleep(1)

#Xpath Parent Child traverse()
driver.find_element(By.XPATH,"//form/div[1]/input").send_keys("demo@gmail.com")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR,"form div:nth-child(2) input").send_keys("12345")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR,"#confirmPassword").send_keys("12345")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR,".btn.btn-custom.btn-block").click()
time.sleep(1)
