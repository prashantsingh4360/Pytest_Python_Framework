import time
from selenium.webdriver import ActionChains
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.goindigo.in/")
print(driver.title)
print(driver.current_url)

#handle the alert
alert=driver.switch_to.alert
alert.accept()
time.sleep(2)

time.sleep(50)
button=driver.find_element(By.CSS_SELECTOR,"img[alt='chat']")

action=ActionChains(driver)
action.move_to_element(button).click()

time.sleep(5)
print("ChatBot opened")

# wait=WebDriverWait(driver,50)
# wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//*[text()='Droupadi Murmu']")))
#


# driver.close()



