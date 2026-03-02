from pages.todo_page import TodoPage

def test_todo_flow(driver):

    driver.find_element("id", "to-do-list").click()
    driver.switch_to.window(driver.window_handles[1])

    todo = TodoPage(driver)

    task = "Estudiar Selenium"
    todo.add_task(task)
    todo.complete_task(task)
    todo.delete_task(task)

    assert not todo.is_task_present(task)