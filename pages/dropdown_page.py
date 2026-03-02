from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class DropdownPage:

    def __init__(self, driver):
        self.driver = driver
        self.dropdown = (By.ID, "dropdowm-menu-1")

    def select_by_text(self, text):
        Select(self.driver.find_element(*self.dropdown)).select_by_visible_text(text)

    def select_by_value(self, value):
        Select(self.driver.find_element(*self.dropdown)).select_by_value(value)

    def select_by_index(self, index):
        Select(self.driver.find_element(*self.dropdown)).select_by_index(index)