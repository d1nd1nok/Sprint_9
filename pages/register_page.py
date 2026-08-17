import allure
from locators.register_page_locator import RegisterPageLocator
from pages.base_page import BasePage


class RegisterPage(BasePage):

    @allure.step('Ввести имя: {first_name}')
    def enter_first_name(self, first_name):
        self.set_text(RegisterPageLocator.FIRST_NAME, first_name)

    @allure.step('Ввести фамилию: {last_name}')
    def enter_last_name(self, last_name):
        self.set_text(RegisterPageLocator.LAST_NAME, last_name)

    @allure.step('Ввести имя пользователя: {username}')
    def enter_username(self, username):
        self.set_text(RegisterPageLocator.USERNAME, username)

    @allure.step('Ввести email: {email}')
    def enter_email(self, email):
        self.set_text(RegisterPageLocator.EMAIL_INPUT, email)

    @allure.step('Ввести пароль')
    def enter_password(self, password):
        self.set_text(RegisterPageLocator.PASSWORD_INPUT, password)

    @allure.step('Нажать кнопку "Создать аккаунт"')
    def click_register_button(self):
        self.click_element(RegisterPageLocator.REGISTER_BUTTON)
