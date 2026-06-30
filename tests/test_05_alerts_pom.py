from pages.alerts_page import AlertsPage


def test_javascript_alerts_pom(page, settings):
    alerts_page = AlertsPage(page).goto(settings["alerts_url"])

    alerts_page.trigger_alert_and_accept()
    alerts_page.expect_result_to_contain("You successfully clicked an alert")

    alerts_page.trigger_confirm_and_dismiss()
    alerts_page.expect_result_to_contain("You clicked: Cancel")

    test_message = "aboba"
    alerts_page.trigger_prompt_and_type(test_message)
    alerts_page.expect_result_to_contain(f"You entered: {test_message}")