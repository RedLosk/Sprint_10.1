from selenium.webdriver.common.by import By


class TaxiWaitPageLocators:

    TITLE_SEARCH_CAR = (By.XPATH, "//*[@class='order-header-title' and text()='Поиск машины']")
    TITLE_WAIT_CAR = (By.XPATH, "//*[@class='order-header-title' and contains(., 'мин. и приедет')]")
    SEARCH_TIMER = (By.XPATH, "//*[@class='order-header-time']")
    CAR_NUMBER = (By.XPATH, "//*[@class='order-number']/*[@class='number']")
    CAR_ICON = (By.XPATH, "//*[@class='order-number']/*[contains(@src, '/static/media/economy')]")
    DRIVER_NAME = (By.XPATH, "//*[@class='order-btn-group']/div[2]")
    DRIVER_PHOTO = (By.XPATH, "//*[@class='order-btn-group']//*[contains(@src, '/static/media/bender')]")
    DRIVER_RATING = (By.XPATH, "//*[@class='order-btn-group']//*[@class='order-btn-rating']")
    BUTTON_TO_CLICK = (By.XPATH, "//*[text()='{}']/../*[@class='order-button']")
    ORDER_PRICE = (By.XPATH, "//*[@class='o-d-h' and text()='Еще про поездку']/../*[@class='o-d-sh']")
