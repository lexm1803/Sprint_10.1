import allure
import pytest
from pages.main_page import MainPage
from utils.route_data import RouteAddress, RouteChoseMode, TariffOptions

@allure.feature('Паннель с выбором маршрута')
class TestChoseRoutePannel:

    @allure.title('Проверка что при вводе двух адресов отображается паннель с выбором маршрута')
    def test_is_choose_route_panel_visible(self, main_page: MainPage):
        with allure.step('Вводим 2 адреса в форму'):
            main_page.input_addres_fill_address_form(RouteAddress.FROM, RouteAddress.TO)

        with allure.step('Проверяем отображение паннели с выбором маршрута'):
            pannel = main_page.wait_loading_choose_route_options()

            assert pannel

    @allure.title('Проверка информации преордера при вводе одинаковых адресов')
    def test_get_detail_info_preorder_data(self, main_page: MainPage, subtests):
        with allure.step('Вводим 2 одинаковых адреса в форму'):
            main_page.input_addres_fill_address_form(RouteAddress.FROM, RouteAddress.FROM)
            main_page.wait_loading_choose_route_options()

        with allure.step('Получаем информацию преордера из панели с выбором маршрута'):
            data = main_page.choose_route_get_detail_preorder_info()

        with allure.step('Проверяем детальную информацию на нулевую стоимость и 0 минут'):
            with subtests.test(msg = 'Стоимость'):
                assert data['price'] == 'Авто Бесплатно', f'Данные не соответствуют {data["price"]}'
            with subtests.test(msg = 'Время поездки'):
                assert data['duration'] == 'В пути 0 мин.', f'Данные не соответствуют {data["duration"]}'

    @allure.title('Проверка переключения между видами маршрутов Оптимальный/Быстрый')
    def test_chose_active_tab_route_mode(self, main_page_with_fill_address: MainPage, subtests):
        main_page = main_page_with_fill_address
        with allure.step('Переключаемся на таб "Оптимальный"'):
            main_page.choose_route_options(RouteChoseMode.OPTIMAL)

        with allure.step('Проверки что таб Быстрый не активен, а таб Оптимальный - активен'):
            with subtests.test(msg = 'Таб оптимальный'):
                assert main_page.choose_route_is_route_options_active(RouteChoseMode.OPTIMAL), 'Таб не активен'
            with subtests.test(msg = 'Таб быстрый'):
                assert not main_page.choose_route_is_route_options_active(RouteChoseMode.FASTER), "Таб по прежнему активен"

    @allure.title('Проверка перерасчета времени и стоимости маршрута при смене опций')
    def test_detail_info_preorder_data_is_different(self, main_page_with_fill_address: MainPage, subtests):
        main_page = main_page_with_fill_address
        main_page.wait_loading_choose_route_options()

        with allure.step('Получаем детальную информацию преордера о маршруте опции "Быстрый"'):
            main_page.choose_route_options(RouteChoseMode.OPTIMAL)
            optimal_detail = main_page.choose_route_get_detail_preorder_info()


        with allure.step('Переключаем таб на опцию "Оптимальный" и получаем детальную информацию преордера'):
            main_page.choose_route_options(RouteChoseMode.FASTER)
            faster_detail = main_page.choose_route_get_detail_preorder_info()

        with allure.step('Проверяем произошел ли перерасчет времемн и стоимости маршрута'):
            with subtests.test(msg = 'Получение цены по маршруту "Быстрый"'):
                assert faster_detail['price'], f"Текст не был получен {faster_detail['price']}"
            with subtests.test(msg = 'Получение цены по маршруту "Оптимальный"'):
                assert optimal_detail['price'], f"Текст не был получен {optimal_detail['price']}"
            with subtests.test(msg = 'Время поездки по маршруту "Бытрый"'):
                assert faster_detail['duration'], f"Текст не был получен {faster_detail['duration']}"
            with subtests.test(msg = 'Время поездки по маршруту "Оптимальный'):
                assert optimal_detail['duration'], f"Текст не был получен {optimal_detail['duration']}"
            with subtests.test(msg = 'Сравнение цены маршрута тарифа "Быстрый" и "Оптимальный"'):
                pytest.xfail('Заведен дефект. При переключении марщрута с оптимального на быстрый не происходит перерасчет времени маршрута, а только стоимость.')
                assert faster_detail['price'] != optimal_detail['price'], f"Информация идентичная или ее не удалось получить {faster_detail['price']} {optimal_detail['price']}"
            with subtests.test(msg = 'Сравнение времени маршрутов "Быстрый" и "оптимальный"'):
                assert faster_detail['duration'] != optimal_detail['duration'], f"Информация идентичная или ее не удалось получить {faster_detail['duration']} {optimal_detail['duration']}"

    @allure.title('Проверка активности типов передвижения при выборе маршрута "Свой"')
    def test_is_active_trip_type_with_mine_options(self, main_page_with_fill_address: MainPage):
        main_page = main_page_with_fill_address

        with allure.step('Переключение на опцию "Свой"'):
            main_page.choose_route_options(RouteChoseMode.MINE)

        with allure.step('Проверка активности типов передвижения'):
            assert main_page.choose_route_check_all_transport_options_available(), 'Типы передвижения не были получены, либо они не активны'

    @allure.title('Проверка кнопки при выборе маршрута "Быстрый"')
    def test_assertion_faster_order_button(self, main_page_with_fill_address: MainPage, subtests):
        main_page = main_page_with_fill_address

        with allure.step('Таб с опцией "Быстрый" выбран по умолчанию. Проверяем активность кнокпи и текст на ней'):
            info = main_page.choose_route_get_order_button_info()
            with subtests.test(msg = 'Провека текста на кнопке'):
                assert info['text'] == 'Вызвать такси', f"Текст на кнопке отличается: {info['text']}"
            with subtests.test(msg = 'Проверка активности кнопки'):
                assert info['is_active'], "Кнопка оформления заказа не активна"

    @allure.title('Проверка кнопки при выборе маршрута "Свой" и типа передвижения "драйв"')
    def test_assertion_mine_route_in_drive_trip_order_button(self, main_page_with_fill_address: MainPage, subtests):
        main_page = main_page_with_fill_address

        with allure.step('Переключаемся на таб "Свой"'):
            main_page.choose_route_options(RouteChoseMode.MINE)
            main_page.choose_route_check_all_transport_options_available()

        with allure.step('Выбираем тип передвижения "Драйв"'):
            main_page.choose_route_select_transport_type(TariffOptions.DRIVE)

        with allure.step('Проверяем активность кнопки оформления заказа и текст на кнопке'):
            info = main_page.choose_route_get_order_button_info()
            with subtests.test(msg = 'Проверка текста на кнопке'):
                assert info['text'] == 'Забронировать', f"Текст на кнопке отличается: {info['text']}"
            with subtests.test(msg = 'Проверка активности кнопки'):
                assert info['is_active'], "Кнопка оформления заказа не активна"