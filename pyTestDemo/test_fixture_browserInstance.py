import time


from selenium.webdriver.common.by import By


def testE2E(BrowserInstance):
    driver = BrowserInstance
    driver.get("https://rahulshettyacademy.com/angularpractice/")
    time.sleep(2)
    driver.find_element(By.NAME,"name").send_keys("Prashant")
    time.sleep(2)
    print("Program executed successfully")
