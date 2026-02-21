from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException

class BaseComponent:
    def __init__(self, driver: WebDriver, timeout: int = 45):
        self.driver = driver
        self.wait = WebDriverWait(driver=driver, timeout=timeout)
        self.actions = ActionChains(driver=driver)

    def find_element(self, locator) -> WebElement:
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_elements(self, locator) -> list:
        try:
            el = self.wait.until(EC.visibility_of_any_elements_located(locator))
            return el
        except TimeoutException:
            return []

    def wait_clickable(self, locator) -> WebElement:
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click_js(self, locator) -> None:
        el = self.wait_clickable(locator)
        self.driver.execute_script("arguments[0].click();", el)

    def scroll_into_view(self, locator) -> None:
        el = self.find_element(locator)
        self.driver.execute_script('arguments[0].scrollIntoView({block: "center"});', el)

    def send_keys(self, locator, text: str) -> None:
        el = self.find_element(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator) -> str:
        el = self.find_element(locator)
        return el.text.strip()

    def wait_invisibility(self, locator) -> bool:
        try:
            self.wait.until(EC.invisibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def get_attribute(self, locator, attribute: str) -> str:
        el = self.find_element(locator)
        return el.get_attribute(attribute)

    def is_element_visible(self, locator) -> bool:
        try:
            self.find_element(locator)
            return True
        except TimeoutException:
            return False

    def hover(self, locator) -> None:
        el = self.find_element(locator)
        self.actions.move_to_element(el).perform()

    def clear_field(self, locator):
        el = self.find_element(locator)
        el.clear()

    def wait_expeced_text(self, locator, text: str):
        return self.wait.until(EC.text_to_be_present_in_element(locator, text))

    def wait_text_to_be_changed(self, locator, text: str):
        return self.wait.until_not(EC.text_to_be_present_in_element(locator, text))