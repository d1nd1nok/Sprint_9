import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Найти элемент на странице')
    def find_element(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Кликнуть по элементу')
    def click_element(self, locator):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(locator)
        ).click()

    @allure.step('Ввести текст в поле')
    def set_text(self, locator, text):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Открыть страницу {url}')
    def open_page(self, url):
        self.driver.get(url)

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Дождаться, что URL содержит "{url_part}"')
    def wait_for_url_contains(self, url_part):
        WebDriverWait(self.driver, 10).until(
            EC.url_contains(url_part)
        )
        return self.driver.current_url

    @allure.step('Найти элемент без ожидания видимости')
    def find_element_directly(self, locator):
        return self.driver.find_element(*locator)

    @allure.step('Проверить, что элемент отображается')
    def is_element_displayed(self, locator):
        return self.find_element(locator).is_displayed()
