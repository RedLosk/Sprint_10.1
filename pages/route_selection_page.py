import allure
from locators.route_selection_page_locators import RouteSelectionPageLocators
from pages.base_page import BasePage


class RouteSelectionPage(BasePage):

    @allure.step("Получить элемент с видом маршрута")
    def get_route_mode_element(self, mode):
        locator = self.get_locator_with_value(RouteSelectionPageLocators.ROUTE_MODE, mode)
        return self.check_element_visible(locator)

    @allure.step("Кликнуть на элемент с видом маршрута")
    def click_route_mode(self, mode):
        locator = self.get_locator_with_value(RouteSelectionPageLocators.ROUTE_MODE, mode)
        return self.click_element(locator)

    @allure.step("Получить элемент с типом передвижения")
    def get_move_type_element(self, move_type):
        locator = self.get_locator_with_value(RouteSelectionPageLocators.MOVE_TYPE, move_type.lower())
        return self.check_element_visible(locator)

    @allure.step("Кликнуть на элемент с типом передвижения")
    def click_move_type(self, move_type):
        locator = self.get_locator_with_value(RouteSelectionPageLocators.MOVE_TYPE, move_type.lower())
        return self.click_element(locator)

    @allure.step("Получить информацию о стоимости")
    def get_price_info(self):
        return self.get_element_text(RouteSelectionPageLocators.TEXT_WITH_PRICE)

    @allure.step("Получить информацию о времени в пути")
    def get_time_info(self):
        return self.get_element_text(RouteSelectionPageLocators.TEXT_WITH_DURATION)

    @allure.step("Получить название круглой кнопки")
    def get_round_button_name(self):
        return self.get_element_text(RouteSelectionPageLocators.BUTTON_ROUND)

    @allure.step("Кликнуть на круглую кнопку")
    def click_round_button(self):
        self.click_element(RouteSelectionPageLocators.BUTTON_ROUND)
        self.check_element_invisible(RouteSelectionPageLocators.BUTTON_ROUND)

    @allure.step("Проверить активность круглой кнопки")
    def is_round_button_enabled(self):
        element = self.check_element_visible(RouteSelectionPageLocators.BUTTON_ROUND)
        return element.is_enabled()
