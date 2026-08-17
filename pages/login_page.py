import allure
from locators.login_page_locator import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Нажать кнопку "Создать аккаунт"')
    def click_create_account_button(self):
        self.click_element(LoginPageLocators.CREATE_ACC_BUTTON)

    @allure.step('Нажать кнопку "Войти"')
    def click_login_button(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Ввести email: {email}')
    def enter_email(self, email):
        self.set_text(LoginPageLocators.EMAIL_INPUT, email)

    @allure.step('Ввести пароль')
    def enter_password(self, password):
        self.set_text(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step('Проверить отображение формы авторизации')
    def is_authorization_form_displayed(self):
        return self.is_element_displayed(LoginPageLocators.AUTHORIZATION_FORM)
