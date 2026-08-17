from selenium.webdriver.common.by import By


class MainPageLocator:
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(),'Выход')]")
    CREATE_RECIPE_BUTTON = (By.XPATH, "//a[contains(text(),'Создать рецепт')]")
