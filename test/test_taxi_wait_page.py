import allure
import pytest
from data import Data
from pages.taxi_wait_page import TaxiWaitPage


class TestTaxiWaitPage:

    @allure.title("Проверка отображения элементов окна поиска машины")
    def test_taxi_wait_page_check_car_search_elements(self, order_taxi):
        taxi_wait_page = TaxiWaitPage(order_taxi[0])
        element = taxi_wait_page.get_car_search_title_element()
        assert element.is_displayed()
        element = taxi_wait_page.get_car_search_timer_element()
        assert element.is_displayed()
        for value in Data.TAXI_WAIT_BUTTONS:
            element = taxi_wait_page.get_button_element(value)
            assert element.is_displayed()

    @allure.title("Проверка отображения элементов окна совершённого заказа")
    def test_taxi_wait_page_check_order_elements(self, order_taxi):
        taxi_wait_page = TaxiWaitPage(order_taxi[0])
        element = taxi_wait_page.get_order_title_element()
        assert element.is_displayed()
        for element in taxi_wait_page.get_car_data_elements():
            assert element.is_displayed()
        for element in taxi_wait_page.get_driver_data_elements():
            assert element.is_displayed()
        for value in Data.TAXI_WAIT_BUTTONS:
            element = taxi_wait_page.get_button_element(value)
            assert element.is_displayed()

    @allure.title("Проверка совпадения стоимости по тарифу и стоимости совершённого заказа")
    def test_taxi_wait_page_check_price(self, order_taxi):
        taxi_wait_page = TaxiWaitPage(order_taxi[0])
        taxi_wait_page.get_order_title_element()
        assert order_taxi[1] == taxi_wait_page.get_order_price()

    @allure.title("Проверка закрытия окна совершённого заказа по кнопке 'Отменить'")
    @pytest.mark.xfail(reason="Окно не закрывается")
    def test_taxi_wait_page_check_button_cancel(self, order_taxi):
        taxi_wait_page = TaxiWaitPage(order_taxi[0])
        taxi_wait_page.get_order_title_element()
        taxi_wait_page.click_button("Отменить")
        assert taxi_wait_page.check_order_title_invisible()
