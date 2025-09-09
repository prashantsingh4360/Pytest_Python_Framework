import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
time.sleep(2)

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
# driver.find_element(By.CSS_SELECTOR,".promoCode").send_keys("rahulshettyacademy")
# driver.find_element(By.CSS_SELECTOR,".promoBtn").click()
# time.sleep(10)
#
# message=driver.find_element(By.CSS_SELECTOR,"span[class='promoInfo']").text
# assert message=="Code applied ..!"


###############################

#compare the total amt

prices=driver.find_elements(By.XPATH,"//tr/td[5]")
sum1 = 0

for price in prices:
    if price.text!= "Total":
        print(price)
        sum1 = sum1 + int(price.text)

print(sum1)
UImessage=int(driver.find_element(By.CSS_SELECTOR,".totAmt").text)

assert sum1 == UImessage
print("Program Executed")








