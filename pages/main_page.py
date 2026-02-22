import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(self.driver.base_url)
        self.check_element_visible(MainPageLocators.INPUT_FROM)

    @allure.step("Заполнить адреса маршрута")
    def fill_route_addresses(self, address_from, address_to):
        self.fill_element_with_value(MainPageLocators.INPUT_FROM, address_from)
        self.fill_element_with_value(MainPageLocators.INPUT_TO, address_to)

    @allure.step("Получить адрес точки маршрута на карте")
    def get_map_point_address(self, index):
        method, selector = MainPageLocators.MAP_POINT
        locator = (method, f"({selector})[{index}]")
        return self.get_element_text(locator)
