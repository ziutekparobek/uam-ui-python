from playwright.sync_api import expect
from pages.base_page import BasePage


class LoginPage(BasePage):
    @property
    def username_input(self):
        return self.page.get_by_label("Username")

    @property
    def password_input(self):
        return self.page.get_by_label("Password")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name="Login")

    @property
    def logout_button(self):
        return self.page.get_by_role("link", name="Logout")

    @property
    def flash_message(self):
        return self.page.locator("#flash")

    def login_with(self, username: str, password: str) -> "LoginPage":
        """Wpisuje dane i klika przycisk logowania."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return self

    def logout(self) -> "LoginPage":
        self.logout_button.click()
        return self

    def expect_flash_message(self, text: str) -> "LoginPage":
        expect(self.flash_message).to_contain_text(text)
        return self

    def expect_login_page_visible(self) -> None:
        expect(self.page.get_by_role("heading", name="Login Page")).to_be_visible()