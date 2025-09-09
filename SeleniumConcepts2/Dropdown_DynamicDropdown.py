import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
time.sleep(2)

driver.find_element(By.ID,"autosuggest").send_keys("Ind")
time.sleep(2)

countries = driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")


for country in countries:
    if(country.text == 'India'):
        country.click()
        time.sleep(2)
        print("India is selected")
        break
