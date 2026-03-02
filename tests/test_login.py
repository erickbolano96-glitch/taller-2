import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username,password,expected", [
    ("webdriver", "webdriver123", "validation succeeded"),
    ("wrong", "wrong", "validation failed")
])
def test_login(driver, username, password, expected):

    driver.find_element("id", "login-portal").click()
    driver.switch_to.window(driver.window_handles[1])

    login = LoginPage(driver)
    login.login(username, password)

    assert login.get_alert_text() == expected