import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)

#store the checkbox elements
checkBoxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")

print(len(checkBoxes))


#loop to handle the multiple checkbox

for checkbox in checkBoxes:
    if checkbox.get_attribute("value") == "option3":
        checkbox.click()
        assert checkbox.is_selected()
        print("loop executed")
        break



#select the radio control

radioButtons=driver.find_elements(By.CSS_SELECTOR,".radioButton")
radioButtons[2].click()
assert radioButtons[2].is_selected()
time.sleep(2)

#Verify the assert

assert driver.find_element(By.ID,"displayed-text").is_displayed()
driver.find_element(By.ID,"hide-textbox").click()
assert not driver.find_element(By.ID,"displayed-text").is_displayed()
