from playwright.sync_api import expect
from pages.base_page import BasePage


class UploadPage(BasePage):
    @property
    def file_input(self):
        return self.page.locator("#file-upload")

    @property
    def upload_button(self):
        return self.page.get_by_role("button", name="Upload")

    @property
    def uploaded_files_panel(self):
        return self.page.locator("#uploaded-files")

    def upload_file(self, file_path: str) -> "UploadPage":
        self.file_input.set_input_files(file_path)
        self.upload_button.click()
        return self

    def expect_uploaded_file_name(self, filename: str) -> None:
        expect(self.uploaded_files_panel).to_have_text(filename)