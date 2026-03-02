from selenium.webdriver.common.by import By

class AlertsPage:

    def __init__(self, driver):
        self.driver = driver

    def handle_alert(self):
        self.driver.find_element(By.ID, "button1").click()
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.accept()
        return text

    def handle_confirm(self):
        self.driver.find_element(By.ID, "button4").click()
        alert = self.driver.switch_to.alert
        text = alert.text
        alert.dismiss()
        return text

    def handle_prompt(self, input_text):
        self.driver.find_element(By.ID, "button2").click()
        alert = self.driver.switch_to.alert
        alert.send_keys(input_text)
        text = alert.text
        alert.accept()
        return text