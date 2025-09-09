import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
time.sleep(2)

radio1=driver.find_element(By.XPATH,"(//input[@class='radioButton'])[1]")
contextClickButton=driver.find_element(By.XPATH,"//button[@id='openwindow']")
SelectCountry=driver.find_element(By.CSS_SELECTOR,".inputs.ui-autocomplete-input")



action=ActionChains(driver)

# action.click(radio1).perform()
# time.sleep(2)
# action.click(contextClickButton).perform()
#action.context_click(contextClickButton).perform()


# action.click_and_hold()
# action.double_click()
# action.drag_and_drop()
# action.key_down("Value","Element")
# action.key_up("Value","Element")
# action.move_to_element(SelectCountry).click().send_keys("Prashant").perform()
# time.sleep(2)
# action.scroll_to_element()







print("Program executed")








