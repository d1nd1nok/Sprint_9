import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from pages.main_page import MainPage
from pages.create_recipe_page import CreateRecipePage
from test_data import generate_user_data, generate_recipe_data
from urls import LOGIN_URL, REGISTER_URL, CREATE_RECIPE_URL


@pytest.fixture
def driver():
    selenoid_url = os.environ.get("SELENOID_URL")
    if selenoid_url:
        options = Options()
        options.set_capability("browserName", "chrome")
        options.set_capability("browserVersion", "128.0")
        options.set_capability("selenoid:options", {
            "enableVNC": True,
            "enableVideo": False
        })
        driver = webdriver.Remote(
            command_executor=selenoid_url,
            options=options
        )
    else:
        driver = webdriver.Chrome()
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open_page(LOGIN_URL)
    return page


@pytest.fixture
def register_page(driver):
    page = RegisterPage(driver)
    page.open_page(REGISTER_URL)
    return page


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def registered_user(register_page, user_data):
    register_page.enter_first_name(user_data["first_name"])
    register_page.enter_last_name(user_data["last_name"])
    register_page.enter_username(user_data["username"])
    register_page.enter_email(user_data["email"])
    register_page.enter_password(user_data["password"])
    register_page.click_register_button()
    register_page.wait_for_url_contains("signin")
    return user_data


@pytest.fixture
def recipe_data():
    return generate_recipe_data()


@pytest.fixture
def logged_in_user(driver, registered_user):
    login_page = LoginPage(driver)
    login_page.open_page(LOGIN_URL)
    login_page.enter_email(registered_user["username"])
    login_page.enter_password(registered_user["password"])
    login_page.click_login_button()
    login_page.wait_for_url_contains("recipes")
    return registered_user


@pytest.fixture
def create_recipe_page(driver, logged_in_user):
    page = CreateRecipePage(driver)
    page.open_page(CREATE_RECIPE_URL)
    return page
