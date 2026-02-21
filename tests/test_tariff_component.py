import allure
import pytest
from pages.main_page import MainPage
from utils.tariff_description import DescriptionsTariff, TariffField

@allure.feature('Панель с тарифами')
class TestTariffsPanel:

    @allure.title('Проверка открытия тарифной сетки')
    def test_tarifs_grid_activity(self, main_page_with_tariffs_pannel: MainPage, subtests):
        main_page = main_page_with_tariffs_pannel

        with allure.step('Ожидаем открытия тарифной сетки'):
            main_page.taxi_tariff_wait_component()

        with allure.step('Получаем список всех тарифов'):
            tarrifs = main_page.taxi_tariff_name_list()

        with allure.step('Проверка активности первого из тарифов и количества отображаемых тарифов'):
            with subtests.test(msg = 'Проверка активности тарифа'):
                assert main_page.taxi_tariff_active(tarrifs[0])
            with subtests.test(msg = 'Проверка отображения всех тарифов'):
                assert len(tarrifs) == 6

    @allure.step('Проверка информации тултипов в тарифах')
    def test_tariffs_tooltip_info(self, main_page_with_tariffs_pannel: MainPage, subtests):
        main_page = main_page_with_tariffs_pannel

        with allure.step('Ожидаем открытия тарифной сетки'):
            main_page.taxi_tariff_wait_component()

        with allure.step('Получаем список тарифов'):
            tariffs_name = main_page.taxi_tariff_name_list()

        with allure.step('Кликаем по каждому тарифу и получаем информацию из тултипов'):
            actual_tooltips = {}
            for name in tariffs_name:
                main_page.taxi_tariff_click(name)
                tooltip = main_page.taxi_tariff_descrition_i(name)
                actual_tooltips[name] = tooltip

        with allure.step('Сверяем полученные данные с ТЗ'):

            for name, actual in actual_tooltips.items():
                with subtests.test(msg=name):

                    if name in ['Сонный', 'Разговорчивый']:
                        pytest.xfail(f"Заведен дефект. Ошибка в описании тарифа {name}")

                    expected = DescriptionsTariff.get_tariff_descr(name)
                    assert actual['title'] == expected.TITLE, f"Ошибка в заголовке тарифа {name}: Актуальный {actual['title']} != ожидаемый {expected.TITLE}" # type: ignore
                    assert actual['description'] == expected.DESCR, f"Ошибка в описании тарифа {name}: Актуальный {actual['description']} != ожидаемый {expected.DESCR}" # type: ignore

    @allure.title('Проверка видимости блока с вводом информации для заказа')
    def test_check_info_input_and_order_button(self, main_page_with_tariffs_pannel: MainPage, subtests):
        main_page = main_page_with_tariffs_pannel

        with allure.step('Проверяем видимость полей для ввода и кнопки заказа'):
            fields = main_page.taxi_tariff_is_fields_visible()

            for name, is_active in fields.items():
                with subtests.test(msg=name):
                    assert is_active, f'Поле {name} не видно'

    @allure.title('Проверка плейсхолдеров блока с вводом информации для заказа')
    def test_check_info_input_and_order_button_placeholder(self, main_page_with_tariffs_pannel: MainPage, subtests):
        main_page = main_page_with_tariffs_pannel

        with allure.step('Получаем актуальные тексты с фронтэнда'):
            actual_fields = main_page.taxi_tariff_get_text_fields()

        with allure.step('Сверяем тексты плейсхолдеров с ожидаемыми'):
            expected_text = TariffField.get_info_dict()

            for key in expected_text:
                with subtests.test(msg=f"Сверяем поле {key}"):
                    actual_val = actual_fields.get(key.lower())
                    expected_val = expected_text.get(key)

                    assert actual_val == expected_val, f'Текст поля {key}: {actual_val} не совпадает с ожидаемым {expected_val}'

