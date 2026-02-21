from selenium.webdriver.common.by import By

class OrderTaxiModalComponentLocator:
    MODAL_TITLE = (By.XPATH, ".//*[@class='order-header-title']")
    MODAL_TIME = (By.XPATH, ".//*[@class='order-header-time']")
    CAR_IMAGE = (By.XPATH, ".//img[@alt='Car']")
    CAR_NUMBER = (By.XPATH, ".//*[@class='number']")
    DRIVER_IMAGE = (By.XPATH, ".//*[@class='order-btn-rating']/../img")
    DRIVER_RATING = (By.XPATH, ".//*[@class='order-btn-rating']")
    DRIVER_NAME = (By.XPATH, ".//div[@class='order-button']/following-sibling::div")
    CANCEL_BUTTON = (By.XPATH, ".//div[text()='Отменить']/../button")
    CANCEL_BUTTON_TEXT = (By.XPATH, ".//div[text()='Отменить']")
    DETAILS_BUTTON = (By.XPATH, ".//div[text()='Детали']/../button")
    DETAILS_BUTTON_TEXT = (By.XPATH, ".//div[text()='Детали']")
    PRICE = (By.XPATH, ".//*[text()='Стоимость - ']")