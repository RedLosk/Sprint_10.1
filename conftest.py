import pytest
from data import Data
from selenium import webdriver
from pages.main_page import MainPage
from pages.route_selection_page import RouteSelectionPage
from pages.taxi_order_page import TaxiOrderPage


BROWSER = "Chrome"

@pytest.fixture
def driver():
    browser = BROWSER.title()
    if browser == "Chrome":
        driver = webdriver.Chrome()
    elif browser == "Firefox":
        driver = webdriver.Firefox()
    else:
        raise NameError(f"Браузер {browser} не поддерживается")
    driver.set_window_size(1920, 1080)
    driver.base_url = Data.BASE_URL
    driver.timeout = 5
    yield driver
    driver.quit()

@pytest.fixture
def set_addresses(driver):
    main_page = MainPage(driver)
    main_page.open()
    main_page.fill_route_addresses(Data.ADDRESSES[0], Data.ADDRESSES[1])
    return driver

@pytest.fixture
def call_taxi(set_addresses):
    route_selection_page = RouteSelectionPage(set_addresses)
    route_selection_page.click_route_mode("Быстрый")
    route_selection_page.click_round_button()
    return set_addresses

@pytest.fixture
def order_taxi(call_taxi):
    taxi_order_page = TaxiOrderPage(call_taxi)
    taxi_order_page.click_tariff_card_element("Рабочий")
    tariff_price = taxi_order_page.get_active_tariff_price()
    taxi_order_page.click_laptop_table_switch()
    taxi_order_page.click_order_button()
    return call_taxi, tariff_price
