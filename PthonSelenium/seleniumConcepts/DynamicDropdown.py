import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
time.sleep(2)

driver.find_element(By.ID,'autosuggest').send_keys("ind")
time.sleep(2)

#store the list of elements
countries=driver.find_elements(By.CSS_SELECTOR,"li[class='ui-menu-item'] a")
print("Number of country suggested is ",len(countries))

#loop to select the INDIA as country
for country in countries:
    if country.text == "India":
        country.click()
        break

time.sleep(2)

# print(driver.find_element(By.ID,'autosuggest').text)

GetValue=driver.find_element(By.ID,'autosuggest').get_attribute("value")
print(GetValue)
assert GetValue=="India"

driver.close()


