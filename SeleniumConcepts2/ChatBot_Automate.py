import time
from selenium.webdriver import ActionChains, Keys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.perplexity.ai/?utm_source=chatgpt.com")
print(driver.title)
print(driver.current_url)

time.sleep(5)
wait=WebDriverWait(driver,50)
textfield=wait.until(expected_conditions.presence_of_element_located((By.XPATH,"//div[@id='ask-input']//p")))
textfield.send_keys("who is the president of india")
time.sleep(5)

#Press enter
action=ActionChains(driver)
action.send_keys(Keys.ENTER).perform()
time.sleep(50)


# driver.close()



