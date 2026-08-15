import allure
from pages.login_page import LoginPage
from urls import LOGIN_URL


class TestRegisterPage:

    @allure.title('Успешная регистрация перенаправляет на страницу логина')
    def test_register_redirects_to_login_page(self, register_page, user_data):
        register_page.enter_first_name(user_data["first_name"])
        register_page.enter_last_name(user_data["last_name"])
        register_page.enter_username(user_data["username"])
        register_page.enter_email(user_data["email"])
        register_page.enter_password(user_data["password"])
        register_page.click_register_button()

        current_url = register_page.wait_for_url_contains("signin")
        assert current_url == LOGIN_URL

    @allure.title('После регистрации отображается форма авторизации')
    def test_register_shows_authorization_form(self, driver, register_page, user_data):
        register_page.enter_first_name(user_data["first_name"])
        register_page.enter_last_name(user_data["last_name"])
        register_page.enter_username(user_data["username"])
        register_page.enter_email(user_data["email"])
        register_page.enter_password(user_data["password"])
        register_page.click_register_button()

        login_page = LoginPage(driver)
        assert login_page.is_authorization_form_displayed()
