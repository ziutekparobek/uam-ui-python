from pages.login_page import LoginPage


def test_login_failure_scenario(page, settings):
    """Kryterium: Dla błędnych danych pojawia się błąd."""
    login_page = LoginPage(page).goto(settings["login_url"])

    login_page.login_with("bad_user", "invalid_password")
    
    login_page.expect_flash_message("Your username is invalid!")


def test_login_success_and_logout_scenario(page, settings):
    """Kryteria: Dla poprawnych danych sukces, po wylogowaniu powrót do ekranu logowania."""
    login_page = LoginPage(page).goto(settings["login_url"])

    login_page.login_with("tomsmith", "SuperSecretPassword!")
    
    login_page.expect_flash_message("You logged into a secure area!")

    login_page.logout()
    login_page.expect_flash_message("You logged out of the secure area!")
    login_page.expect_login_page_visible()