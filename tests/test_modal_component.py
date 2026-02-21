import allure
import pytest
from pages.main_page import MainPage
from utils.regular_pattern import Patterns


@allure.feature('Модельное окно заказа')
class TestModalComponent:
    @allure.title('Проверка появления модального окна ожидания автомобиля')
    def test_taxi_order_modal_is_active(self, main_page_with_tariffs_pannel: MainPage):
        main_page = main_page_with_tariffs_pannel

        with allure.step('Выбираем тариф "Рабочий"'):
            main_page.taxi_tariff_click('Рабочий')

        with allure.step('Нажимаем на кнопку оформления зазка'):
            main_page.taxi_tariff_click_order_button()

        with allure.step('Ожидаем появления модального окна'):
            main_page.modal_taxi_wait_loading()

        with allure.step('Проверяем появление модального окна'):
            title = main_page.modal_taxi_get_title()
            assert title, 'Модальное окно не было загружено'

    @allure.title('Проверка элементов модального окна ожидания автомобиля')
    def test_taxi_order_modal_elements(self, main_page_with_work_shooses_tarif: MainPage, subtests):
        main_page = main_page_with_work_shooses_tarif

        with allure.step('Кликаем на спойлер "Требования к заказу"'):
            main_page.taxi_tariff_click_requirements_options()

        with allure.step('Выбираем опцию "Столик для ноутбука"'):
            main_page.taxi_tariff_click_laptop_checkbox_options()

        with allure.step('Нажимаем на кнопку оформления зазка'):
            main_page.taxi_tariff_click_order_button()

        with allure.step('Ожидаем появления модального окна'):
            main_page.modal_taxi_wait_loading()

        with allure.step('Получаем текст элементов модального окна ожидания автомобиля'):
            title = main_page.modal_taxi_get_title().strip()
            time_data = main_page.modal_taxi_get_time().strip()
            cancel_button = main_page.modal_taxi_get_cancel_button_text().strip()
            details_text = main_page.modal_taxi_get_details_button_text().strip()

        with allure.step('Проверяем элементы модального окна'):
            with subtests.test(msg="Заголовок окна"):
                assert title == 'Поиск машины', f'Заголовок {title} не соответствует'

            with subtests.test(msg="Таймер"):
                assert time_data != '00:00', f'Таймер не запустился {time_data}'

            with subtests.test(msg="Кнопка отменить"):
                assert cancel_button == 'Отменить', f'Текст кнопки отмены заказа {cancel_button} не соответствует.'

            with subtests.test(msg="Кнопка детали"):
                assert details_text == 'Детали', f'Текст кнопки деталей заказа {details_text} не соответствует.'

    @allure.title('Проверка элементов окна завершенного заказа')
    def test_taxi_order_complited_order(self, main_page_with_work_shooses_tarif: MainPage, subtests):
        main_page = main_page_with_work_shooses_tarif

        with allure.step('Кликаем на спойлер "Требования к заказу"'):
            main_page.taxi_tariff_click_requirements_options()

        with allure.step('Выбираем опцию "Столик для ноутбука"'):
            main_page.taxi_tariff_click_laptop_checkbox_options()

        with allure.step('Нажимаем на кнопку оформления зазка'):
            main_page.taxi_tariff_click_order_button()

        with allure.step('Ожидаем появления модального окна'):
            main_page.modal_taxi_wait_loading()

        with allure.step('Ожидаем изменения статуса заказа'):
            main_page.modal_taxi_wait_changed_title()

        with allure.step('Получаем информацию о завершенном заказе'):
            title = main_page.modal_taxi_get_title()
            car_number = main_page.modal_taxi_get_car_number()

            driver_rating = main_page.modal_taxi_get_driver_rating()
            driver_name = main_page.modal_taxi_get_driver_name()
            cancel_button_text = main_page.modal_taxi_get_cancel_button_text()
            detail_button_text = main_page.modal_taxi_get_details_button_text()

        with allure.step('Проверяем отображение элемемнтов модального окна завершенного заказа'):
            with subtests.test(msg="Заголовок окна"):
                assert 'мин. и приедет' in title, f'Заголовок модального окна не изменился, или не корректен {title}'

            with subtests.test(msg="Номер автомобиля"):
                assert Patterns.validate_car_number(car_number), f'Номер {car_number} не по ГОСТу'

            with subtests.test(msg="Рейтинг водителя"):
                assert driver_rating != '', 'Рейтинг водителя не отобразился'

            with subtests.test(msg="Имя водителя"):
                assert driver_name != '', 'Имя водителя не отобразилось'

            with subtests.test(msg="Текст кнопки отмены заказа"):
                assert cancel_button_text == 'Отменить', f'Текст кнопки отмена заказа не отобразился, или некорректен {cancel_button_text}'

            with subtests.test(msg="Текст кнопки деталей заказа"):
                assert detail_button_text == 'Детали', f'Текст кнопки "Детали" не отобразился, или некорректен. {detail_button_text}'

            with subtests.test(msg="Иконка автомобиля"):
                assert main_page.modal_taxi_is_car_image_visible(), 'Иконка автомобиля не отобазилась.'

            with subtests.test(msg="Фото водителя"):
                assert main_page.modal_taxi_is_photo_active(), 'Фото водителя не отобразилось'

    @allure.title('Проверка стоимости тарифа преордера со стоимостью итогового заказа')
    @pytest.mark.xfail(reason='Заведен дефект. Некорректная подгрузка цены в деталях завершенного заказа')
    def test_preorder_price_eq_complited_order(self, main_page_get_tariff_price: MainPage):
        main_page, price = main_page_get_tariff_price

        with allure.step('Нажимаем на кнопку оформления заказа'):
            main_page.taxi_tariff_click_order_button()

        with allure.step('Ожидаем появления модального окна'):
            main_page.modal_taxi_wait_loading()

        with allure.step('Ожидаем изменения статуса заказа'):
            main_page.modal_taxi_wait_changed_title()

        with allure.step('Нажимаем на кнопку "Детали"'):
            main_page.modal_taxi_click_details_button()

        with allure.step('Проверяем совпадает ли цена тарифа с ценой звершенного заказа'):
            actual_price = main_page.modal_taxi_get_detail_price()

            assert f'Стоимость - {price}'.replace(" ", "") == actual_price.replace(" ", ""), f'Стоимость {actual_price} отличается от тарифа {price}'
    
    @allure.title('Проверка стоимости тарифа преордера со стоимостью итогового заказа')
    @pytest.mark.xfail(reason='Заведен дефект. Модальное окно заказа не закрывается. Кнопка не работает')
    def test_cancel_order(self, main_page_get_tariff_price: MainPage):
        main_page, _ = main_page_get_tariff_price

        with allure.step('Нажимаем на кнопку оформления заказа'):
            main_page.taxi_tariff_click_order_button()

        with allure.step('Ожидаем появления модального окна'):
            main_page.modal_taxi_wait_loading()

        with allure.step('Ожидаем изменения статуса заказа'):
            main_page.modal_taxi_wait_changed_title()

        with allure.step('Нажимаем на кнопку отмены заказа'):
            main_page.modal_taxi_click_cancel_button()

        with allure.step('Проверяем, что окно закрылось'):
            assert not main_page.modal_taxi_is_photo_active(), 'Модальное окно заказа не закрылось'
