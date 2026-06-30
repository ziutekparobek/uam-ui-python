from pages.dynamic_loading_page import DynamicLoadingPage


def test_dynamic_loading_elements_pom(page, settings):
    loading_page = DynamicLoadingPage(page).goto(settings["dynamic_loading_1_url"])
    loading_page.click_start()
    loading_page.expect_hello_world_visible()