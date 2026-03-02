from selenium.webdriver.common.by import By

class TodoPage:

    def __init__(self, driver):
        self.driver = driver
        self.input_task = (By.CSS_SELECTOR, "input[type='text']")
        self.add_btn = (By.CSS_SELECTOR, "i.fa-plus")

    def add_task(self, task):
        self.driver.find_element(*self.input_task).send_keys(task)
        self.driver.find_element(*self.add_btn).click()

    def complete_task(self, task):
        self.driver.find_element(By.XPATH, f"//li[text()='{task}']").click()

    def delete_task(self, task):
        self.driver.find_element(By.XPATH, f"//li[text()='{task}']/span").click()

    def is_task_present(self, task):
        return task in self.driver.page_source