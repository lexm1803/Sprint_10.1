from allure import step
from components.base_component import BaseComponent
from locators.chosoe_route_component_locator import ChooseRouteComponentLocator as LC
from selenium.common.exceptions import TimeoutException
from utils.route_data import TariffOptions

class ChooseRouteComponent(BaseComponent):

    @step('Ожидание появления панели с выбором маршрута')
    def wait_loading_pannel(self):
        try:
            el = self.find_element(LC.CHOOSE_ROUTE_COMPONENT)
            return el
        except TimeoutException:
            raise TimeoutException('Паннель с выбором маршрута не загружена')

    @step('Проверка загрузки панели с выбором маршрута')
    def is_pannel_active(self):
        try:
            self.wait_loading_pannel()
            return True
        except TimeoutException:
            return False

    @step('Получение списка опций выбора маршрута')
    def get_route_mods_tab(self) -> list:
        els = self.find_elements(LC.ROUTE_MODE_TABS)
        return els

    @step('Выбрать опцию {name}')
    def click_mode_tab(self, name: str):
        tabs = self.get_route_mods_tab()

        for tab in tabs:
            if name.strip().lower() in tab.text.strip().lower():
                tab.click()
                return self

        raise ValueError('Опция {name} не найдена. Глянь файлик route_data.py')

    @step('Проверка активности таба с выбранной опцией {name}')
    def is_mode_active(self, name: str) -> bool:
        tabs = self.get_route_mods_tab()

        for tab in tabs:
            if name.strip().lower() in tab.text.strip().lower():
                return 'active' in tab.get_attribute('class')

        return False

    @step('Проверка предварительной стоимости и времени маршрута')
    def get_details_preorder(self) -> dict:
        price = self.get_text(LC.ROUTE_PRICE).strip()
        duration = self.get_text(LC.ROUTE_DURATION).strip()
        if price and duration:
            return {
                'price': price,
                'duration': duration
            }
        raise TimeoutException('Детальная информация о заказе не была получена')

    @step('Клик на кнопку заказа такси')
    def click_order_button(self):
        self.click_js(LC.ROUTE_ORDER_BUTTON)

    @step('Проверка активности кнопки заказа')
    def is_button_active(self):
        try:
            self.is_element_visible(LC.ROUTE_ORDER_BUTTON)
            return True
        except TimeoutException:
            return False

    @step('Получение текста кнопки заказа')
    def get_text_order_button(self) -> str:
        return self.get_text(LC.ROUTE_ORDER_BUTTON)

    @step('Проверка активности опции транспорта {name}')
    def is_transport_options_active(self, name: str) -> bool:
        locator = LC.get_transport_option(name)
        classess = self.get_attribute(locator, 'class') or ''
        return 'disabled' not in classess.lower()

    @step('Проверка активности всех опций транспорта')
    def is_all_transpirt_options_active(self) -> bool:
        opt_name = TariffOptions.get_tarif_options_list()
        return all(self.is_transport_options_active(opt) for opt in opt_name)

    @step('Выбор опции транспорта {name}')
    def click_transport_options(self, name: str):
        locator = LC.get_transport_option(name)
        self.click_js(locator)


