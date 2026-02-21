from selenium.webdriver.common.by import By

class InputAddressComponentLocators:
    ROUTE_FROM_INPUT = (By.ID, "from")
    ROUTE_TO_INPUT = (By.ID, "to")
    MAP_POINTS = (By.XPATH, ".//ymaps[contains(@class, 'route-pin__text')]//ymaps[@id]/ymaps")