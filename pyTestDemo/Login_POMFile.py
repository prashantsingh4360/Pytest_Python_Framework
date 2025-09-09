from selenium.webdriver.common.by import By


class loginpage():

    def __init__(self,driver):
        self.driver=driver
        self.user_name=(By.NAME,"name")

    def login(self):
        self.driver.find_element(*self.user_name).send_keys("Prashant2")