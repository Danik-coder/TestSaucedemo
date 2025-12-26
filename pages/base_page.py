"""
Базовый класс для всех Page Object
"""
from playwright.sync_api import Page, expect
import allure


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    @allure.step("Открыть URL: {url}")
    def open(self, url: str):
        self.page.goto(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self) -> str:
        return self.page.url

    @allure.step("Проверить, что элемент видим: {selector}")
    def is_element_visible(self, selector: str, timeout: int = 5000) -> bool:
        try:
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)
            return True
        except:
            return False

    @allure.step("Ввести текст '{text}' в поле {selector}")
    def fill_input(self, selector: str, text: str):
        self.page.fill(selector, text)

    @allure.step("Кликнуть на элемент {selector}")
    def click(self, selector: str):
        self.page.click(selector)

    @allure.step("Получить текст элемента {selector}")
    def get_text(self, selector: str) -> str:
        return self.page.locator(selector).inner_text()

    @allure.step("Сделать скриншот")
    def take_screenshot(self, name: str):
        screenshot = self.page.screenshot()
        allure.attach(screenshot, name=name, attachment_type=allure.attachment_type.PNG)