import allure
from pages.create_recipe_page import CreateRecipePage


class TestCreateRecipe:

    @allure.title('Создание рецепта: отображается карточка с корректным названием')
    def test_create_recipe_shows_card_with_correct_name(
        self, driver, create_recipe_page, recipe_data
    ):
        create_recipe_page.enter_recipe_name(recipe_data["name"])
        create_recipe_page.add_ingredient(
            recipe_data["ingredient"], recipe_data["ingredient_amount"]
        )
        create_recipe_page.enter_cooking_time(recipe_data["cooking_time"])
        create_recipe_page.enter_description(recipe_data["description"])
        create_recipe_page.upload_image("default_recipe_photo.jpg")
        create_recipe_page.click_create_recipe()

        recipe_page = CreateRecipePage(driver)
        assert recipe_page.is_recipe_card_displayed(), \
            "Карточка созданного рецепта не отображается"
        assert recipe_page.get_recipe_title() == recipe_data["name"], \
            "Название рецепта не совпадает с введённым при создании"
