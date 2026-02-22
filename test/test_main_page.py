import allure
from data import Data
from pages.main_page import MainPage


class TestMainPage:

    @allure.title("Проверка отображения заданных точек маршрута на карте")
    def test_main_page_check_map_points(self, set_addresses):
        main_page = MainPage(set_addresses)
        assert Data.ADDRESSES[0] in main_page.get_map_point_address(1)
        assert Data.ADDRESSES[1] in main_page.get_map_point_address(2)
