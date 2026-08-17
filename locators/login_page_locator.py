from selenium.webdriver.common.by import By


class LoginPageLocators:
    CREATE_ACC_BUTTON = (By.XPATH, "//a[@href='/signup']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    AUTHORIZATION_FORM = (By.XPATH, "//form[.//button[contains(text(), 'Войти')]]")
