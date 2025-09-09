import time
from unittest import expectedFailure

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(1)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
# time.sleep(2)

driver.find_element(By.CSS_SELECTOR,".search-keyword").send_keys("ber")
time.sleep(2)

#loop to get all the search product

results=driver.find_elements(By.XPATH,"//div[@class='products']/div")

count=len(results)
assert count>0

for result in results:
    result.find_element(By.XPATH,"div/button").click()
    time.sleep(2)
    # driver.find_element(By.XPATH,"//div[@class='products']/div/div/button")


driver.find_element(By.CSS_SELECTOR,"img[alt='Cart']").click()
# time.sleep(2)
driver.find_element(By.XPATH,"//button[text()='PROCEED TO CHECKOUT']").click()
# time.sleep(5)
driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
# time.sleep(10)

wait=WebDriverWait(driver,10)
message=wait.until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR,"span[class='promoInfo']"))).text


# message=driver.find_element(By.CSS_SELECTOR,"span[class='promoInfo']").text
print(message)
assert message=="Code applied ..!"








