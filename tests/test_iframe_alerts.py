from pages.iframe_page import IframePage
from pages.alerts_page import AlertsPage

def test_iframe_and_alerts(driver):

    # IFRAME
    driver.find_element("id", "iframe").click()
    driver.switch_to.window(driver.window_handles[1])

    iframe = IframePage(driver)
    iframe.switch_to_iframe()
    iframe.click_inside()
    iframe.switch_to_main()

    # ALERTS
    driver.get("https://webdriveruniversity.com/Popup-Alerts/index.html")

    alerts = AlertsPage(driver)

    assert "I am an alert box!" in alerts.handle_alert()
    assert "Press a button!" in alerts.handle_confirm()
    assert "I am a prompt box!" in alerts.handle_prompt("Hola")