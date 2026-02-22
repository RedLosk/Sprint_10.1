import allure
import pytest
from data import Data
from pages.taxi_order_page import TaxiOrderPage


class TestTaxiOrderPage:

    @allure.title("Проверка отображения элементов с тарифами")
    def test_taxi_order_page_check_tariff_elements(self, call_taxi):
        taxi_order_page = TaxiOrderPage(call_taxi)
        classes_list = list()
        for tariff in Data.TAXI_TARIFFS.keys():
            element = taxi_order_page.get_tariff_card_element(tariff)
            classes_list.append(element.get_attribute("class"))
            assert element.is_displayed()
        assert classes_list.count("tcard active") == 1
        assert classes_list.count("tcard") == len(classes_list) - 1

    @allure.title("Проверка информации об активном тарифе")
    @pytest.mark.parametrize("tariff", [
        "Рабочий", "Отпускной", "Утешительный", "Глянцевый",
        pytest.param("Сонный", marks=pytest.mark.xfail(reason="Девиз от другого тарифа")),
        pytest.param("Разговорчивый",  marks=pytest.mark.xfail(reason="Девиз от другого тарифа"))
    ])
    def test_taxi_order_page_check_active_tariff_info(self, call_taxi, tariff):
        taxi_order_page = TaxiOrderPage(call_taxi)
        taxi_order_page.click_tariff_card_element(tariff)
        taxi_order_page.move_to_active_tariff_info()
        assert taxi_order_page.get_active_tariff_info() == f"{tariff} - {Data.TAXI_TARIFFS[tariff]}"

    @allure.title("Проверка отображения полей с текстом под тарифами")
    def test_taxi_order_page_check_fields_with_text(self, call_taxi):
        taxi_order_page = TaxiOrderPage(call_taxi)
        for value in Data.TAXI_ORDER_FIELDS:
            element = taxi_order_page.get_field_with_text_element(value)
            assert element.is_displayed()
