import os

import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.create_recipe_page_locator import CreateRecipePageLocator
from pages.base_page import BasePage


class CreateRecipePage(BasePage):

    @allure.step('Ввести название рецепта: {name}')
    def enter_recipe_name(self, name):
        self.set_text(CreateRecipePageLocator.RECIPE_NAME_INPUT, name)

    @allure.step('Ввести время приготовления: {time} мин.')
    def enter_cooking_time(self, time):
        self.set_text(CreateRecipePageLocator.COOKING_TIME_INPUT, str(time))

    @allure.step('Ввести описание рецепта')
    def enter_description(self, text):
        self.set_text(CreateRecipePageLocator.RECIPE_DESCRIPTION, text)

    @allure.step('Загрузить изображение: {file_path}')
    def upload_image(self, file_path):
        input_el = self.driver.find_element(
            *CreateRecipePageLocator.IMAGE_UPLOAD_INPUT
        )
        input_el.send_keys(os.path.abspath(file_path))

    @allure.step('Выбрать тег "Завтрак"')
    def select_tag_breakfast(self):
        self.click_element(CreateRecipePageLocator.TAG_BREAKFAST)

    @allure.step('Добавить ингредиент: {ingredient_name}, количество: {amount}')
    def add_ingredient(self, ingredient_name, amount):
        self.set_text(
            CreateRecipePageLocator.INGREDIENT_INPUT, ingredient_name
        )
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                CreateRecipePageLocator.INGREDIENT_DROPDOWN_ITEM
            )
        )
        self.click_element(CreateRecipePageLocator.INGREDIENT_DROPDOWN_ITEM)
        self.set_text(
            CreateRecipePageLocator.INGREDIENT_AMOUNT_INPUT, str(amount)
        )
        self.click_element(CreateRecipePageLocator.ADD_INGREDIENT_BUTTON)

    @allure.step('Нажать кнопку "Создать рецепт"')
    def click_create_recipe(self):
        self.click_element(CreateRecipePageLocator.SUBMIT_BUTTON)

    @allure.step('Получить название рецепта из карточки')
    def get_recipe_title(self):
        return self.find_element(
            CreateRecipePageLocator.RECIPE_CARD_TITLE
        ).text

    @allure.step('Проверить отображение карточки рецепта')
    def is_recipe_card_displayed(self):
        return self.is_element_displayed(
            CreateRecipePageLocator.RECIPE_CARD_TITLE
        )
