from selenium.webdriver.remote.webelement import WebElement
from components.input_addres_component import InputAddressComponent
from components.choose_route_component import ChooseRouteComponent
from components.taxi_tariff_mode_component import TaxiTariffOptionsComponent
from components.order_taxi_modal_component import OrderTaxiModalComponent
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)
        self.__input_address = None
        self.__choose_route = None
        self.__taxi_tariff = None
        self.__modal = None

    @property
    def input_address(self) -> InputAddressComponent:
        if self.__input_address is None:
            self.__input_address = InputAddressComponent(self.driver)
        return self.__input_address

    @property
    def choose_route(self) -> ChooseRouteComponent:
        if self.__choose_route is None:
            self.__choose_route = ChooseRouteComponent(self.driver)
        return self.__choose_route

    @property
    def taxi_tariff(self) -> TaxiTariffOptionsComponent:
        if self.__taxi_tariff is None:
            self.__taxi_tariff = TaxiTariffOptionsComponent(self.driver)
        return self.__taxi_tariff

    @property
    def modal(self) -> OrderTaxiModalComponent:
        if self.__modal is None:
            self.__modal = OrderTaxiModalComponent(self.driver)
        return self.__modal

    def input_addres_fill_address_form(self, address_from: str, address_to: str) -> 'MainPage':
        (self.input_address.send_from_address(address_from)
         .send_to_address(address_to))
        return self

    def input_addres_clear_addres_fields(self) -> 'MainPage':
        self.input_address.clear_addres_fields()
        return self

    def input_addres_get_map_text_and_count_points(self) -> dict:
        count = self.input_address.get_map_points_count()
        text = self.input_address.get_text_map_points()
        return {
            'count': count,
            'text': text
        }

    def wait_loading_choose_route_options(self) -> WebElement:
        try:
            el= self.choose_route.wait_loading_pannel()
            return el
        except TimeoutException as e:
            raise e

    def choose_route_options(self, mode_name: str) -> 'MainPage':
        self.choose_route.click_mode_tab(mode_name)
        return self

    def choose_route_is_route_options_active(self, mode_name: str) -> bool:
        return self.choose_route.is_mode_active(mode_name)

    def choose_route_get_detail_preorder_info(self) -> dict:
        return self.choose_route.get_details_preorder()

    def choose_route_select_transport_type(self, transport_name: str) -> 'MainPage':
        self.choose_route.click_transport_options(transport_name)
        return self

    def choose_route_check_all_transport_options_available(self) -> bool:
        return self.choose_route.is_all_transpirt_options_active()

    def choose_route_get_order_button_info(self) -> dict:
        return {
            'text': self.choose_route.get_text_order_button(),
            'is_active': self.choose_route.is_button_active()
        }

    def choose_route_click_order_button(self) -> 'MainPage':
        self.choose_route.click_order_button()
        return self

    def taxi_tariff_active(self, name: str) -> bool:
        return self.taxi_tariff.is_tariff_active(name)

    def taxi_tariff_name_list(self) -> list:
        return self.taxi_tariff.get_tariff_names_list()

    def taxi_tariff_wait_component(self) -> 'MainPage':
        self.taxi_tariff.wait_tariff_options()
        return self

    def taxi_tariff_descrition_i(self, title) -> dict:
        return self.taxi_tariff.get_description_tariff(title)

    def taxi_tariff_click(self, name: str) -> 'MainPage':
        self.taxi_tariff.click_tariff_options(name)
        return self

    def taxi_tariff_is_fields_visible(self) -> dict:
        return {
            'Телефон': self.taxi_tariff.is_phone_field_visible(),
            'Способ оплаты': self.taxi_tariff.is_payment_visible(),
            'Комментарий для водителя': self.taxi_tariff.is_comment_field_visible(),
            'Требования к заказу': self.taxi_tariff.is_requrements_spoiler_visible(),
            'Кнопка оплаты': self.taxi_tariff.is_order_button_visible()
        }

    def taxi_tariff_get_text_fields(self) -> dict:
        return {
            'phone': self.taxi_tariff.get_text_phone_field(),
            'payment': self.taxi_tariff.get_text_payment(),
            'comment': self.taxi_tariff.get_text_comment_field(),
            'requirement': self.taxi_tariff.get_text_rqurement(),
            'button_text': self.taxi_tariff.get_text_order_button()
        }

    def taxi_tariff_click_order_button(self):
        self.taxi_tariff.click_order_button()
        return self

    def taxi_tariff_click_requirements_options(self):
        self.taxi_tariff.click_requirements_order_options()
        return self

    def taxi_tariff_click_laptop_checkbox_options(self):
        self.taxi_tariff.click_laptop_checkbox()
        return self

    def taxi_tariff_get_tariff_price(self):
        return self.taxi_tariff.get_tariff_price()

    def modal_taxi_wait_loading(self):
        self.modal.wait_load_modal()
        return self

    def modal_taxi_get_title(self):
        return self.modal.get_text_modal_title()

    def modal_taxi_get_time(self):
        return self.modal.get_time()

    def modal_taxi_is_photo_active(self):
        return self.modal.is_photo_driver_active()

    def modal_taxi_get_driver_rating(self):
        return self.modal.get_driver_rating()

    def modal_taxi_get_driver_name(self):
        return self.modal.get_driver_name()

    def modal_taxi_is_car_image_visible(self):
        return self.modal.is_car_image_active()

    def modal_taxi_get_car_number(self):
        return self.modal.get_text_car_number()

    def modal_taxi_get_cancel_button_text(self):
        return self.modal.get_cancel_button_text()

    def modal_taxi_get_details_button_text(self):
        return self.modal.get_details_button_text()

    def modal_taxi_click_cancel_button(self):
        self.modal.click_cancel_button()
        return self

    def modal_taxi_click_details_button(self):
        self.modal.click_detail_info_button()
        return self

    def modal_taxi_get_detail_price(self):
        return self.modal.get_detial_price()

    def modal_taxi_wait_changed_title(self):
        self.modal.wait_changed_title_modal()
        return self
    