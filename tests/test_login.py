import pytest
import allure
from playwright.sync_api import Page
from pages import LoginPage, InventoryPage
from utils.config import TestConfig


@allure.feature("Авторизация")
@allure.story("Логин пользователей")

class TestLogin:
    @allure.title("Тест 1: успешный логин пользователем standard_user")
    @allure.description("Проверка успешной авторизации с корректными учетными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_success_login_standart_user(self, page: Page):
        with allure.step("Инициализация страниц"):
            login_page = LoginPage(page, TestConfig.BASE_URL)
            inventory_page = InventoryPage(page)

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step("Выполнить логин"):
            login_page.login(TestConfig.STANDART_USER, TestConfig.PASSWORD)

        with allure.step("Проверить успешный переход на страницу каталога"):
            assert inventory_page.is_inventory_page_opened(), "URL не соотвествует странице инвентаря"
            assert inventory_page.is_inventory_container_visible(), "Контейнер инвентаря не отображается"
            assert inventory_page.is_inventory_list_visible(), "Список товаров не отображается"

        with allure.step("Проверить наличие основных элементов страницы"):
            assert inventory_page.is_cart_visible(), "Корзина не отображается"

        with allure.step("Проверить наличие товаров"):
            items_count = inventory_page.get_item_count()
            assert items_count > 0, f"Товары не отображаются, количетво {items_count}"

        login_page.take_screenshot("successful_login")


    @allure.title("Тест 2: логин с неверным паролем")
    @allure.description("Проверка отображения ошибки при вводе неправильного пароля")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_wrong_user(self, page: Page):
        with allure.step("Инициализация страницы логина"):
            login_page = LoginPage(page, TestConfig.BASE_URL)

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step("Попытка залогиниться с неверным паролем"):
            login_page.login(TestConfig.STANDART_USER, TestConfig.WRONG_PASSWORD)

        with allure.step("Проверить отображение сообщения об ошибке"):
            assert login_page.is_error_message_displayed(), "Сообщение об ошибке не отображается"
            error_text = login_page.get_error_message()
            assert TestConfig.ERROR_WRONG_CREDENTIALS in error_text, \
            f"Tекст ошибки некорректен. Ожидалось: '{TestConfig.ERROR_WRONG_CREDENTIALS}', получено: '{error_text}'"

        with allure.step("Проверить, что осталось на странице логина"):
            assert TestConfig.BASE_URL in login_page.get_current_url(), "URL изменился, хотя не должен был"

        login_page.take_screenshot("wrong_password_error")


    @allure.title("Тест 3: Логин заблокированного пользователя (locked_out_user)")
    @allure.description("Проверка отображения ошибки при входе заблокированного пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_locked_out_user(self, page: Page):
        with allure.step("Инициализация страницы логина"):
            login_page = LoginPage(page, TestConfig.BASE_URL)

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step("Попытаться залогиниться от заблокированного пользователя"):
            login_page.login(TestConfig.LOCKED_OUT_USER, TestConfig.PASSWORD)

        with allure.step("Проверить отображение о блокировке"):
            assert login_page.is_error_message_displayed(), "Сообщение об ошибки не отображается"
            error_text = login_page.get_error_message()
            assert TestConfig.ERROR_LOCKED_OUT in error_text, \
            f"Текст ошибки некорректен. Ожидалось {TestConfig.ERROR_LOCKED_OUT}, получено: '{error_text}'"

        with allure.step("Проверить, что осталось на странице логина"):
            assert TestConfig.BASE_URL in login_page.get_current_url(), "URL изменился, хотя не должен был"

        login_page.take_screenshot("locked_out_user")


    @allure.title("Тест 4: Логин с пустыми полями")
    @allure.description("Проверка валидации при попытке входа с пустыми полями")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("username,password,expected_error", [
        ("", "", TestConfig.ERROR_USERNAME_REQUIRED),
        ("", TestConfig.PASSWORD, TestConfig.ERROR_USERNAME_REQUIRED),
        (TestConfig.STANDART_USER, "", TestConfig.ERROR_PASSWORD_REQUIRED),
    ], ids=["empty_both", "empty_username", "empty_password"])

    def test_login_with_empty_fields(self, page: Page, username: str, password: str, expected_error: str):
        with allure.step("Инициализация страницы логина"):
            login_page = LoginPage(page, TestConfig.BASE_URL)

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step(f"Попытаться залогиниться с username='{username}', password='{password}'"):
            login_page.login(username, password)

        with allure.step("Проверить отображение соответсвующего сообщения об ошибке"):
            assert login_page.is_error_message_displayed(), "Сообщение об ошибке не отобржается"
            error_text = login_page.get_error_message()
            assert expected_error in error_text, \
            f"Текст ошибки некорректен. Ожидалось: '{expected_error}', получено: '{error_text}'"

        with allure.step("Проверить что осталось на странице логина"):
            assert TestConfig.BASE_URL in login_page.get_current_url(), "URL изменился, хотя не должен был"

        login_page.take_screenshot(f"empty_fields_error_{username}_{password}")

    @allure.title("Тест 5: Логин пользователя performance_glitch_user")
    @allure.description("Проверка успешного входа пользователем с возможными задержками в производительности")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_performance_glitch_user(self, page: Page):
        with allure.step("Инициализация страниц"):
            login_page = LoginPage(page, TestConfig.BASE_URL)
            inventory_page = InventoryPage(page)

        with allure.step("Открыть страницу логина"):
            login_page.open_login_page()

        with allure.step("Выполнить логин с perfomance_glitch_user"):
            login_page.login(TestConfig.PERFOMANCE_GLITCH_USER, TestConfig.PASSWORD)

        with allure.step("Дождаться загрузки страницы(возможно задержки)"):
            assert  inventory_page.is_inventory_container_visible(timeout=TestConfig.PERFORMANCE_TIMEOUT), \
            "Контейнер инвентаря не отобразился даже с увеличенным таймаутом"

        with allure.step("Проверить успешный переход на страницу каталога"):
            assert inventory_page.is_inventory_page_opened(), "URL не соответствует странице каталога"
            assert inventory_page.is_inventory_list_visible(timeout=TestConfig.PERFORMANCE_TIMEOUT), \
            "Список товаров не отображается"

        with allure.step("Проверить наличие основных элементов страницы"):
            assert inventory_page.is_cart_visible(), "Корзина не отображается"

        with allure.step("Проверить, что товары загрузились корректно"):
            items_count = inventory_page.get_item_count()
            assert items_count > 0, f"Товары не отобразились, количество: {items_count}"

        login_page.take_screenshot("perfomance_glitch_user")