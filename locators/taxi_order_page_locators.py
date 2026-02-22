from selenium.webdriver.common.by import By


class TaxiOrderPageLocators:

    TARIFF_CARD = (By.XPATH, "//*[@class='tcard-title' and text()='{}']/..")
    TARIFF_ACTIVE_INFO = (By.XPATH, "//*[@class='tcard active']/*[contains(@class, 'i-button')]")
    TARIFF_ACTIVE_INFO_TITLE = (By.XPATH, "//*[@class='tcard active']//*[@class='i-title' and text()]")
    TARIFF_ACTIVE_INFO_SLOGAN = (By.XPATH, "//*[@class='tcard active']//*[@class='i-dPrefix' and text()]")
    TARIFF_ACTIVE_PRICE = (By.XPATH, "//*[@class='tcard active']/*[@class='tcard-price' and text()]")
    FIELD_WITH_TEXT = (By.XPATH, "//*[@class='form']//*[text()='{}']")
    SWITCH_LAPTOP_TABLE = (By.XPATH, "//*[@class='switch']/*[@class='slider round']")
    BUTTON_ORDER = (By.XPATH, "//*[@class='smart-button-main' and text()='Ввести номер и заказать']/..")
