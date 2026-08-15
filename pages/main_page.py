import allure
from locators.main_page_locator import MainPageLocator
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Проверить отображение кнопки "Выход"')
    def is_logout_button_displayed(self):
        return self.is_element_displayed(MainPageLocator.LOGOUT_BUTTON)
