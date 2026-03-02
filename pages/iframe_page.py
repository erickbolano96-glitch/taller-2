from selenium.webdriver.common.by import By

class IframePage:

    def __init__(self, driver):
        self.driver = driver

    def switch_to_iframe(self):
        self.driver.switch_to.frame("frame")

    def switch_to_main(self):
        self.driver.switch_to.default_content()

    def click_inside(self):
        self.driver.find_element(By.CSS_SELECTOR, "button").click()