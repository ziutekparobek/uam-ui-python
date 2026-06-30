from playwright.sync_api import expect, Dialog
from pages.base_page import BasePage


class AlertsPage(BasePage):
    @property
    def alert_button(self):
        return self.page.get_by_role("button", name="Click for JS Alert")

    @property
    def confirm_button(self):
        return self.page.get_by_role("button", name="Click for JS Confirm")

    @property
    def prompt_button(self):
        return self.page.get_by_role("button", name="Click for JS Prompt")

    @property
    def result_text(self):
        return self.page.locator("#result")

    def trigger_alert_and_accept(self) -> "AlertsPage":
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.alert_button.click()
        return self

    def trigger_confirm_and_dismiss(self) -> "AlertsPage":
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.confirm_button.click()
        return self

    def trigger_prompt_and_type(self, text: str) -> "AlertsPage":
        self.page.once("dialog", lambda dialog: dialog.accept(text))
        self.prompt_button.click()
        return self

    def expect_result_to_contain(self, text: str) -> None:
        expect(self.result_text).to_contain_text(text)