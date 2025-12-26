from playwright.sync_api import Page
import allure
from pages import BasePage

class InventoryPage(BasePage):
    INVENTORY_CONTAINER = ".inventory_container"
    INVENTORY_LIST = ".inventory_list"
    INVENTORY_ITEM = '.inventory_item'
    SHOPPING_CART = ".shopping_cart_link"

    EXPECTED_URL = "/inventory.html"

    def __init__(self, page: Page):
        super().__init__(page)

    @allure.step("Проверить что страница инвентаря открыта")
    def is_inventory_page_opened(self) -> bool:
        url = self.get_current_url()
        print(url)
        return self.EXPECTED_URL in self.get_current_url()

    @allure.step("Проверить видимость контейнера инвентаря")
    def is_inventory_container_visible(self, timeout: int = 10000) -> bool:
        return self.is_element_visible(self.INVENTORY_CONTAINER, timeout=timeout)

    @allure.step("Проверить видимость списка товаров")
    def is_inventory_list_visible(self, timeout: int = 10000) -> bool:
        return self.is_element_visible(self.INVENTORY_LIST, timeout=timeout)

    @allure.step("Проверить видимость корзины")
    def is_cart_visible(self) -> bool:
        return self.is_element_visible(self.SHOPPING_CART)

    @allure.step("Получить количество товаров на странице")
    def get_item_count(self) -> int:
        return self.page.locator(self.INVENTORY_ITEM).count()
