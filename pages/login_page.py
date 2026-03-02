from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.username = (By.ID, "text")
        self.password = (By.ID, "password")
        self.login_btn = (By.ID, "login-button")

    def login(self, user, pwd):
        self.driver.find_element(*self.username).send_keys(user)
        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.login_btn).click()

    def get_alert_text(self):
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.accept()
        return text