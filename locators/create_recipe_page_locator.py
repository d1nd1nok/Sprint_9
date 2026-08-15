from selenium.webdriver.common.by import By


class CreateRecipePageLocator:
    RECIPE_NAME_INPUT = (
        By.XPATH,
        "//div[contains(text(),'Название рецепта')]"
        "/following-sibling::input"
    )
    COOKING_TIME_INPUT = (
        By.XPATH,
        "//div[contains(text(),'Время приготовления')]"
        "/following-sibling::input"
    )
    RECIPE_DESCRIPTION = (
        By.XPATH, "//textarea[contains(@class,'textareaField')]"
    )
    IMAGE_UPLOAD_INPUT = (
        By.CSS_SELECTOR, "input.styles_fileInput__3HjP3"
    )
    INGREDIENT_INPUT = (
        By.CSS_SELECTOR, "input.styles_ingredientsInput__1zzql"
    )
    INGREDIENT_DROPDOWN_ITEM = (
        By.CSS_SELECTOR, "div.styles_container__3ukwm div:first-child"
    )
    INGREDIENT_AMOUNT_INPUT = (
        By.CSS_SELECTOR, "input.styles_ingredientsAmountValue__2matT"
    )
    ADD_INGREDIENT_BUTTON = (
        By.XPATH, "//div[contains(text(),'Добавить ингредиент')]"
    )
    TAG_BREAKFAST = (
        By.XPATH,
        "//div[contains(@class,'checkbox-container')]"
        "[span[text()='Завтрак']]/button"
    )
    SUBMIT_BUTTON = (
        By.XPATH, "//button[contains(text(),'Создать рецепт')]"
    )
    RECIPE_CARD_TITLE = (
        By.CSS_SELECTOR, "h1.styles_single-card__title__2QMPq"
    )
