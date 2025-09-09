from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://example-chatbot.com")

# Find chat input box
chat_input = driver.find_element(By.CSS_SELECTOR, "input[type='text']")

# Send a message
chat_input.send_keys("Hello")
chat_input.send_keys(Keys.ENTER)

time.sleep(3)

# Get chatbot response
messages = driver.find_elements(By.CSS_SELECTOR, ".chat-message")
for msg in messages:
    print(msg.text)

driver.quit()