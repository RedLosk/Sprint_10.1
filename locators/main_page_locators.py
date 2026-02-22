from selenium.webdriver.common.by import By


class MainPageLocators:

    LOGO = (By.XPATH, "//*[@class='logo-image' and @alt='Яндекс']")
    INPUT_FROM = (By.XPATH, "//*[@class='input' and @id='from']")
    INPUT_TO = (By.XPATH, "//*[@class='input' and @id='to']")
    MAP_POINT = (By.XPATH, "//ymaps[@id]/ymaps[text()]")
