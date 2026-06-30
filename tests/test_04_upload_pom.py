from pathlib import Path
from pages.upload_page import UploadPage


def test_file_upload_pom(page, settings):
    upload_page = UploadPage(page).goto(settings["upload_url"])

    test_file = Path("example.txt")
    test_file.write_text("Testowa zawartosc pliku")

    upload_page.upload_file(str(test_file))

    upload_page.expect_uploaded_file_name("example.txt")

    test_file.unlink()