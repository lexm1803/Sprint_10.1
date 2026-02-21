import allure
from pages.main_page import MainPage
from utils.route_data import RouteAddress

@allure.feature('Точки на карте')
class TestMapPoints:
    @allure.title('Проверка отображения точек на карте')
    def test_map_point_on_different_address(self, main_page: MainPage):
        with allure.step('Вводим 2 разных адреса в форму'):
            main_page.input_addres_fill_address_form(RouteAddress.FROM, RouteAddress.TO)

        with allure.step('Проверка отображения 2х точек на карте'):
            map_data = main_page.input_addres_get_map_text_and_count_points()
            assert map_data['count'] == 2, f'Ожидалось 2 точки на карте, но на карте {map_data["count"]}'