import allure
from locators.taxi_order_page_locators import TaxiOrderPageLocators
from pages.base_page import BasePage


class TaxiOrderPage(BasePage):

    @allure.step("Получить элемент с карточкой тарифа")
    def get_tariff_card_element(self, title):
        locator = self.get_locator_with_value(TaxiOrderPageLocators.TARIFF_CARD, title)
        return self.check_element_visible(locator)

    @allure.step("Кликнуть на элемент с карточкой тарифа")
    def click_tariff_card_element(self, title):
        locator = self.get_locator_with_value(TaxiOrderPageLocators.TARIFF_CARD, title)
        return self.click_element(locator)

    @allure.step("Получить стоимость поездки для активного тарифа")
    def get_active_tariff_price(self):
        return self.get_element_text(TaxiOrderPageLocators.TARIFF_ACTIVE_PRICE)

    @allure.step("Навести курсор на элемент с информацией об активном тарифе")
    def move_to_active_tariff_info(self):
        self.move_to_element(TaxiOrderPageLocators.TARIFF_ACTIVE_INFO)

    @allure.step("Получить информацию об активном тарифе")
    def get_active_tariff_info(self):
        tariff_title = self.get_element_text(TaxiOrderPageLocators.TARIFF_ACTIVE_INFO_TITLE)
        tariff_slogan = self.get_element_text(TaxiOrderPageLocators.TARIFF_ACTIVE_INFO_SLOGAN)
        return f"{tariff_title} - {tariff_slogan}"

    @allure.step("Получить элемент для поля с текстом")
    def get_field_with_text_element(self, text):
        locator = self.get_locator_with_value(TaxiOrderPageLocators.FIELD_WITH_TEXT, text)
        return self.check_element_visible(locator)

    @allure.step("Кликнуть на переключатель 'Столик для ноутбука'")
    def click_laptop_table_switch(self):
        locator = self.get_locator_with_value(TaxiOrderPageLocators.FIELD_WITH_TEXT, "Требования к заказу")
        self.click_element(locator)
        self.click_element(TaxiOrderPageLocators.SWITCH_LAPTOP_TABLE)

    @allure.step("Кликнуть на кнопку 'Ввести номер и заказать'")
    def click_order_button(self):
        self.click_element(TaxiOrderPageLocators.BUTTON_ORDER)
