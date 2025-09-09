from BaseClass import BaseTest
from selenium.webdriver.common.by import By
import time

class LoginTest(BaseTest):
    def test_login(self):
        self.setup()
        self.driver.get("https://example.com/login")
        self.driver.find_element(By.ID, "username").send_keys("admin")
        self.driver.find_element(By.ID, "password").send_keys("admin123")
        self.driver.find_element(By.ID, "login").click()
        time.sleep(2)
        self.teardown()

# # Run the test
# if __name__ == "__main__":
#     test = LoginTest()
#     test.test_login()

test_login()