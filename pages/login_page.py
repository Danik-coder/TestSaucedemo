from playwright.sync_api import Page
import allure
from pages import BasePage

class LoginPage(BasePage):
    USERNAME_INPUT = '[data-test="username"]'
    PASSWORD_INPUT = '[data-test="password"]'
    LOGIN_BUTTON = '[data-test="login-button"]'
    ERROR_MESSAGE = '[data-test="error"]'
    ERROR_BUTTON = '.error_button'

    def __init__(self, page: Page, base_url: str):
        super().__init__(page)
        self.base_url = base_url

    @allure.step("Открыть страницу логина")
    def open_login_page(self):
        self.open(self.base_url)

    @allure.step("Ввести имя пользователя: '{username}'")
    def enter_username(self, username: str):
        self.fill_input(self.USERNAME_INPUT, username)

    @allure.step("Ввести пароль")
    def enter_password(self, password: str):
        self.fill_input(self.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку LOGIN")
    def click_login_button(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Выполнить логин с username={username}")
    def login(self, username: str, password: str):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()

    @allure.step("Проверить наличие сообщения об ошибке")
    def is_error_message_displayed(self) -> bool:
        return self.is_element_visible(self.ERROR_MESSAGE)

    @allure.step("Получить текст сообщения об ошибке")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    @allure.step("Проверить видимость поля PASSWORD")
    def is_password_field_visible(self) -> bool:
        return self.is_element_visible(self.PASSWORD_INPUT)

    @allure.step("Проверить видимость поля USERNAME")
    def is_username_field_visible(self) -> bool:
        return self.is_element_visible(self.USERNAME_INPUT)

    @allure.step("Проверить видимость кнопки login")
    def is_login_field_visible(self) -> bool:
        return self.is_element_visible(self.LOGIN_BUTTON)