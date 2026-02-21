from selenium.webdriver.common.by import By

class TaxiTariffModeComponentLocators:
    # Локатор для получения списка тарифов
    NAMES_LIST_LOCATOR = (By.XPATH, ".//div[@class='tcard-title']")

    # Локаторы для работы с активным тарифом (Имя, иконка инфо, тексты панели инфо)
    ACTIVE_TARIFF_NAME_LOCATOR = (By.XPATH, ".//div[@class='tcard active']/div[@class='tcard-title']")
    ACTIVE_INFO_BUTTON_LOCATOR = (By.XPATH, ".//div[@class='tcard active']/button[@class = 'i-button tcard-i active']")
    ACTIVE_INFO_TITLE_TEXT_LOCATOR = (By.XPATH, ".//div[@class='tcard active']//div[@class = 'i-title']")
    ACTIVE_INFO_DESCRIPTION_LOCATOR = (By.XPATH, ".//div[@class='tcard active']//div[@class = 'i-dPrefix']")
    ACTIVE_INFO_PRICE_LOCATOR = (By.XPATH, ".//div[@class='tcard active']//div[@class = 'tcard-price']")

    # Локаторы для выбора тарифа
    @staticmethod
    def get_taxi_tariff(name: str) -> tuple:
        return (By.XPATH, f".//div[@class='tariff-cards']/div/div[text()='{name}']")

    # Локаторы для проверки активности тарифа
    @staticmethod
    def get_taxi_wrapper_tariff(name: str) -> tuple:
        return (By.XPATH, f".//div[@class='tariff-cards']/div/div[text()='{name}']/..")

    # локаторы для полей с доп информацией
    PHONE_FIELD_TEXT_LOCATOR = (By.CLASS_NAME, "np-text")
    PAYMENT_INFO_TEXT_LOCATOR = (By.CLASS_NAME, "pp-text")
    COMMENT_FIELD_TEXT_LOCATOR = (By.XPATH, ".//input[@id='comment']/../label")
    EXTRA_WISHES_TEXT_LOCATOR = (By.CLASS_NAME, 'reqs-head')
    GET_TAXI_BUTTON_TEXT_LOCATOR = (By.CLASS_NAME, "smart-button-main")
    EXTRA_WISHES_CUT_LOCATOR = (By.CLASS_NAME, 'reqs-arrow')
    LAPTOP_CHECKBOX_LOCATOR = (By.XPATH, ".//*[@class='slider round']")
    PANEL_LOCATOR = (By.XPATH, ".//*[@class='tariff-picker shown']")