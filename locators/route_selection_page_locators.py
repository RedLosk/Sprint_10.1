from selenium.webdriver.common.by import By


class RouteSelectionPageLocators:

    ROUTE_MODE = (By.XPATH, "//*[@class='modes-container']/*[contains(@class, 'mode') and text()='{}']")
    MOVE_TYPE = (By.XPATH, "//*[@class='type-icon' and contains(@src, '/static/media/{}')]/..")
    TEXT_WITH_PRICE = (By.XPATH, "//*[@class='results-text']/*[@class='text']")
    TEXT_WITH_DURATION = (By.XPATH, "//*[@class='results-text']/*[@class='duration']")
    BUTTON_ROUND = (By.XPATH, "//*[@class='button round']")
