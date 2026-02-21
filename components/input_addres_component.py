from allure import step
from components.base_component import BaseComponent
from locators.route_component_locators import InputAddressComponentLocators as LC

class InputAddressComponent(BaseComponent):

    @step('Получить точки маршрута на карте')
    def get_map_points(self):
        els = self.find_elements(LC.MAP_POINTS)
        return els

    @step('Ввести адресс "Откуда": {address}')
    def send_from_address(self, address: str):
        self.send_keys(LC.ROUTE_FROM_INPUT, address)
        return self

    @step('Ввести адресс "Куда": {address}')
    def send_to_address(self, address: str):
        self.send_keys(LC.ROUTE_TO_INPUT, address)
        return self

    @step('Получить количество точек маршрута на карте')
    def get_map_points_count(self) -> int:
        points = self.get_map_points()
        return len(points)

    @step('Очистить форму ввода адресов')
    def clear_addres_fields(self):
        self.clear_field(LC.ROUTE_FROM_INPUT)
        self.clear_field(LC.ROUTE_TO_INPUT)
        return self

    @step('Получить текст точек маршрута')
    def get_text_map_points(self):
        points = self.get_map_points()
        return [point.text.strip() for point in points]