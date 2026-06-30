from playwright.sync_api import expect
from pages.base_page import BasePage


class DynamicLoadingPage(BasePage):
    @property
    def start_button(self):
        return self.page.get_by_role("button", name="Start")

    @property
    def finish_text(self):
        return self.page.locator("#finish")

    def click_start(self) -> "DynamicLoadingPage":
        self.start_button.click()
        return self
        
    def expect_hello_world_visible(self) -> None:
        expect(self.finish_text).to_be_visible(timeout=10000)
        expect(self.finish_text).to_have_text("Hello World!")