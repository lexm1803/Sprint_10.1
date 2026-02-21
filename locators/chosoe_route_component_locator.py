from selenium.webdriver.common.by import By

class ChooseRouteComponentLocator:
    CHOOSE_ROUTE_COMPONENT = (By.XPATH, ".//div[@class='type-picker shown']")
    ROUTE_MODE_TABS = (By.XPATH, ".//div[@class='modes-container']/div[contains(@class, 'mode')]")
    ROUTE_PRICE = (By.CLASS_NAME, 'text')
    ROUTE_DURATION = (By.CLASS_NAME, 'duration')
    ROUTE_ORDER_BUTTON = (By.XPATH, ".//div[@class = 'results-container']//button")

    @staticmethod
    def get_transport_option(name: str) -> tuple:
        return (By.XPATH, f".//img[contains(@src, '{name}')]/..")