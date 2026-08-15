import allure
from pages.login_page import LoginPage
from pages.main_page import MainPage
from urls import MAIN_URL, LOGIN_URL


class TestLoginPage:

    @allure.title('Успешный логин перенаправляет на главную страницу')
    def test_login_redirects_to_main_page(self, driver, registered_user):
        login_page = LoginPage(driver)
        login_page.open_page(LOGIN_URL)
        login_page.enter_email(registered_user["username"])
        login_page.enter_password(registered_user["password"])
        login_page.click_login_button()

        current_url = login_page.wait_for_url_contains("recipes")
        assert current_url == MAIN_URL

    @allure.title('После логина отображается кнопка "Выход"')
    def test_login_shows_logout_button(self, driver, registered_user):
        login_page = LoginPage(driver)
        login_page.open_page(LOGIN_URL)
        login_page.enter_email(registered_user["username"])
        login_page.enter_password(registered_user["password"])
        login_page.click_login_button()

        main_page = MainPage(driver)
        assert main_page.is_logout_button_displayed()
