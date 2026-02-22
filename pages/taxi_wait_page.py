import allure
import re
from locators.taxi_wait_page_locators import TaxiWaitPageLocators
from pages.base_page import BasePage


class TaxiWaitPage(BasePage):

    @allure.step("Получить элемент заголовка окна поиска машины")
    def get_car_search_title_element(self):
        return self.check_element_visible(TaxiWaitPageLocators.TITLE_SEARCH_CAR)

    @allure.step("Получить элемент таймера поиска машины")
    def get_car_search_timer_element(self):
        return self.check_element_visible(TaxiWaitPageLocators.SEARCH_TIMER)

    @allure.step("Получить элемент кнопки")
    def get_button_element(self, text):
        locator = self.get_locator_with_value(TaxiWaitPageLocators.BUTTON_TO_CLICK, text)
        return self.check_element_visible(locator)

    @allure.step("Кликнуть на кнопку")
    def click_button(self, text):
        locator = self.get_locator_with_value(TaxiWaitPageLocators.BUTTON_TO_CLICK, text)
        self.click_element(locator)

    @allure.step("Получить элемент заголовка окна совершённого заказа")
    def get_order_title_element(self):
        self.check_element_invisible(TaxiWaitPageLocators.TITLE_SEARCH_CAR, 45)
        return self.check_element_visible(TaxiWaitPageLocators.TITLE_WAIT_CAR, 20)

    @allure.step("Проверить невидимость заголовка окна совершённого заказа")
    def check_order_title_invisible(self):
        return self.check_element_invisible(TaxiWaitPageLocators.TITLE_WAIT_CAR)

    @allure.step("Получить элементы с данными о машине")
    def get_car_data_elements(self):
        elements = list()
        elements.append(self.check_element_visible(TaxiWaitPageLocators.CAR_NUMBER))
        elements.append(self.check_element_visible(TaxiWaitPageLocators.CAR_ICON))
        return elements

    @allure.step("Получить элементы с данными о водителе")
    def get_driver_data_elements(self):
        elements = list()
        elements.append(self.check_element_visible(TaxiWaitPageLocators.DRIVER_NAME))
        elements.append(self.check_element_visible(TaxiWaitPageLocators.DRIVER_PHOTO))
        elements.append(self.check_element_visible(TaxiWaitPageLocators.DRIVER_RATING))
        return elements

    @allure.step("Получить стоимость заказанной поездки")
    def get_order_price(self):
        self.click_button("Детали")
        order_price = self.get_element_text(TaxiWaitPageLocators.ORDER_PRICE)
        match = re.search(r"(\d+)\s*₽", order_price)
        if match:
            return f"{match.group(1)} ₽"
        return order_price.strip()
