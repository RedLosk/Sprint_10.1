import allure
import pytest
from data import Data
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage


class TestRouteSelectionPage:

    @allure.title("Проверка отображения блока с выбором маршрута")
    def test_route_selection_page_check_elements(self, set_addresses):
        route_selection_page = RouteSelectionPage(set_addresses)
        for mode in Data.ROUTE_MODES:
            element = route_selection_page.get_route_mode_element(mode)
            assert element.is_displayed()
        for move_type in Data.MOVE_TYPES:
            element = route_selection_page.get_move_type_element(move_type)
            assert element.is_displayed()
        assert len(route_selection_page.get_price_info()) > 0
        assert len(route_selection_page.get_time_info()) > 0

    @allure.title("Проверка отображения информации о стоимости и времени для одинаковых адресов")
    @pytest.mark.parametrize("address", [Data.ADDRESSES[0], Data.ADDRESSES[1]])
    def test_route_selection_page_check_info_for_same_addresses(self, driver, address):
        main_page, route_selection_page = MainPage(driver), RouteSelectionPage(driver)
        main_page.open()
        main_page.fill_route_addresses(address, address)
        assert route_selection_page.get_price_info() == Data.PRICE_INFO['Нулевой']
        assert route_selection_page.get_time_info() == Data.TIME_INFO['Нулевой']

    @allure.title("Проверка переключения между разными видами маршрута")
    @pytest.mark.parametrize("mode_from,mode_to", [("Оптимальный", "Быстрый"), ("Быстрый", "Оптимальный")])
    def test_route_selection_page_check_modes_switch(self, set_addresses, mode_from, mode_to):
        route_selection_page = RouteSelectionPage(set_addresses)
        element_from = route_selection_page.click_route_mode(mode_from)
        assert element_from.get_attribute("class") == "mode active"
        price_from = route_selection_page.get_price_info()
        time_from = route_selection_page.get_time_info()
        assert len(price_from) > 0
        assert len(time_from) > 0
        element_to = route_selection_page.click_route_mode(mode_to)
        assert element_from.get_attribute("class") == "mode"
        assert element_to.get_attribute("class") == "mode active"
        price_to = route_selection_page.get_price_info()
        time_to = route_selection_page.get_time_info()
        assert len(price_to) > 0
        assert len(time_to) > 0

    @allure.title("Проверка элементов при переключении на вид маршрута 'Свой'")
    def test_route_selection_page_check_elements_for_mode_own(self, set_addresses):
        route_selection_page = RouteSelectionPage(set_addresses)
        element = route_selection_page.click_route_mode("Свой")
        assert element.get_attribute("class") == "mode active"
        for move_type in Data.MOVE_TYPES:
            element = route_selection_page.get_move_type_element(move_type)
            assert "disabled" not in element.get_attribute("class")

    @allure.title("Проверка круглой кнопки для вида маршрута 'Быстрый'")
    def test_route_selection_page_check_round_button_for_mode_fast(self, set_addresses):
        route_selection_page = RouteSelectionPage(set_addresses)
        route_selection_page.click_route_mode("Быстрый")
        assert route_selection_page.get_round_button_name() == "Вызвать такси"
        assert route_selection_page.is_round_button_enabled()

    @allure.title("Проверка круглой кнопки для вида маршрута 'Свой'/'Драйв'")
    def test_route_selection_page_check_round_button_for_mode_own_drive(self, set_addresses):
        route_selection_page = RouteSelectionPage(set_addresses)
        route_selection_page.click_route_mode("Свой")
        route_selection_page.click_move_type("Drive")
        assert route_selection_page.get_round_button_name() == "Забронировать"
        assert route_selection_page.is_round_button_enabled()
