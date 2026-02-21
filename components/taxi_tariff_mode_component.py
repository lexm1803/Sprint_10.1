from allure import step
from components.base_component import BaseComponent
from locators.taxi_tariff_mode_component_locators import TaxiTariffModeComponentLocators as LC
from selenium.common.exceptions import TimeoutException

class TaxiTariffOptionsComponent(BaseComponent):

    @step('Проверка активности тарифа {name}')
    def is_tariff_active(self, name: str) -> bool:
        classes = self.get_attribute(LC.get_taxi_wrapper_tariff(name), 'class')
        return 'active' in (classes or "")

    @step('Получение имен списка тарифов')
    def get_tariff_names_list(self):
        els = self.find_elements(LC.NAMES_LIST_LOCATOR)
        return [el.text for el in els]

    @step('Ожидание загрузки тарифной сетки')
    def wait_tariff_options(self, retry: int = 3):
        for _ in range(retry):
            els = self.find_elements(LC.NAMES_LIST_LOCATOR)
            if len(els) == 6:
                return True
        raise TimeoutException('Компонент тарифов не был загружен')

    @step('Получение описания активного тарифа из тултипа')
    def get_description_tariff(self, title: str):
        self.hover(LC.ACTIVE_INFO_BUTTON_LOCATOR)
        el = self.wait_expeced_text(LC.ACTIVE_INFO_TITLE_TEXT_LOCATOR, title)
        if el:
            actual_title = self.get_text(LC.ACTIVE_INFO_TITLE_TEXT_LOCATOR)
            description = self.get_text(LC.ACTIVE_INFO_DESCRIPTION_LOCATOR)
            return {
                'title': actual_title,
                'description': description
            }
        raise TimeoutException('Текст не был загружен')

    @step('Выбор тарифа {name}')
    def click_tariff_options(self, name: str):
        locator = LC.get_taxi_tariff(name)
        self.click_js(locator)
        return self

    @step('Проверка видимости поля с телефоном')
    def is_phone_field_visible(self):
        return self.is_element_visible(LC.PHONE_FIELD_TEXT_LOCATOR)

    @step('Проверка видимости выбора способа оплаты')
    def is_payment_visible(self):
        return self.is_element_visible(LC.PAYMENT_INFO_TEXT_LOCATOR)

    @step('Проверка видимости поля "Комментарий водителю"')
    def is_comment_field_visible(self):
        return self.is_element_visible(LC.COMMENT_FIELD_TEXT_LOCATOR)

    @step('Проверка видимости спойлера "требования к заказу"')
    def is_requrements_spoiler_visible(self):
        return self.is_element_visible(LC.EXTRA_WISHES_TEXT_LOCATOR)

    @step('Проверка видимости кнопки оформления заказа')
    def is_order_button_visible(self):
        return self.is_element_visible(LC.GET_TAXI_BUTTON_TEXT_LOCATOR)

    @step('Получаем текст поля "Телефон"')
    def get_text_phone_field(self):
        return self.find_element(LC.PHONE_FIELD_TEXT_LOCATOR).text.strip()

    @step('Получаем текст поля "Способ оплаты"')
    def get_text_payment(self):
        return self.find_element(LC.PAYMENT_INFO_TEXT_LOCATOR).text.strip()

    @step('Получаем текст поля "Комментарий водителю"')
    def get_text_comment_field(self):
        return self.find_element(LC.COMMENT_FIELD_TEXT_LOCATOR).text.strip()

    @step('Получаем текст спойлера "Требования к заказу"')
    def get_text_rqurement(self):
        return self.find_element(LC.EXTRA_WISHES_TEXT_LOCATOR).text.strip()

    @step('Получаем текст кнопки заказа')
    def get_text_order_button(self):
        return self.find_element(LC.GET_TAXI_BUTTON_TEXT_LOCATOR).text.strip()

    @step('Клик на кнопку оформления заказа')
    def click_order_button(self):
        self.click_js(LC.GET_TAXI_BUTTON_TEXT_LOCATOR)
        return self

    @step('Клик на спойлер "Требования к заказу"')
    def click_requirements_order_options(self):
        self.click_js(LC.EXTRA_WISHES_TEXT_LOCATOR)
        return self

    @step('Акивация чекбокса "Нужен столик для ноутбука"')
    def click_laptop_checkbox(self):
        self.click_js(LC.LAPTOP_CHECKBOX_LOCATOR)
        return self

    @step('Получение цены тарифа')
    def get_tariff_price(self):
        return self.get_text(LC.ACTIVE_INFO_PRICE_LOCATOR)