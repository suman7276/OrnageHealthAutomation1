from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.core import driver


class HomePage:

    # Locator
    textbox_username_Xpath = "//input[@name='username']"
    textbox_password_Xpath = "//input[@name='password']"
    textbox_login_Xpath = "//button[@type='submit']"
    # Contractor
    def __init__(self,driver):
        self.driver = driver

    # Actions
    def setUserName(self, username):
        self.wait = WebDriverWait(self.driver, 10)

        self.UsernameText= self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, self.textbox_username_Xpath)
            )
        )
        self.UsernameText.send_keys(username)

    def setPassword(self, password):
        self.PasswordText=self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, self.textbox_password_Xpath)
            )
        )
        self.PasswordText.send_keys(password)

    def setlogin(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, self.textbox_login_Xpath)
            )
        ).click()
    def page_login(self):
        self.dashboard = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//h6[text()='Dashboard']")
            )
        )
