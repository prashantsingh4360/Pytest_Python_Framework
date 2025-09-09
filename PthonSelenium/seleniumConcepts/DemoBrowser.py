import time

from selenium import webdriver

#driver=webdriver.Chrome()
driver=webdriver.Firefox()
time.sleep(1)

driver.maximize_window()
driver.get("https://rahulshettyacademy.com/angularpractice/")
time.sleep(1)
print(driver.title)
print(driver.current_url)

driver.close()
print("script executed successfully")