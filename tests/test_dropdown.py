from pages.dropdown_page import DropdownPage

def test_dropdown(driver):

    driver.find_element("id", "dropdown-checkboxes-radiobuttons").click()
    driver.switch_to.window(driver.window_handles[1])

    dropdown = DropdownPage(driver)

    dropdown.select_by_text("SQL")
    dropdown.select_by_value("python")
    dropdown.select_by_index(2)