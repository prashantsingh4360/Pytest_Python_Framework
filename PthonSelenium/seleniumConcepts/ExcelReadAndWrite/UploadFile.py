import time
from selenium.webdriver.support import expected_conditions

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/upload-download-test/index.html")
time.sleep(2)

toaster_locator=(By.CSS_SELECTOR,".Toastify__toast-body div:nth-child(2)")
driver.find_element(By.ID,"downloadButton").click()



file_input=driver.find_element(By.CSS_SELECTOR,"input[type='file']")
file_Path="C:\\Users\\wanne\\Downloads\\download.xlsx"
#toaster_locator=(By.XPATH,"//div[text()='Updated Excel Data Successfully.']")


#edit the excel and upload
file_input.send_keys(file_Path)
wait=WebDriverWait(driver,5)
wait.until(expected_conditions.visibility_of_element_located(toaster_locator))
time.sleep(2)

PriceValue=driver.find_elements(By.XPATH,"//div[text()='Apple']/parent::div/parent::div/div[@id='cell-4-undefined']/div").text
print(PriceValue)
