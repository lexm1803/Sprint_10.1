from allure import step
from components.base_component import BaseComponent
from locators.order_taxi_modal_component_locator import OrderTaxiModalComponentLocator as LC

class OrderTaxiModalComponent(BaseComponent):

    @step('Ожидание загрузки модального окна')
    def wait_load_modal(self):
        return self.find_element(LC.MODAL_TITLE)

    @step('Получение текста заголовка модального окна')
    def get_text_modal_title(self):
        el = self.wait_load_modal()
        return el.text

    @step('Ожидание окончания таймера и смены заголовка')
    def wait_changed_title_modal(self):
        self.wait_text_to_be_changed(LC.MODAL_TITLE, 'Поиск машины')
        return self

    @step('Получение текста таймера')
    def get_time(self):
        self.wait_text_to_be_changed(LC.MODAL_TIME, '00:00')
        return self.get_text(LC.MODAL_TIME)

    @step('Проверка отображения фотографии водителя')
    def is_photo_driver_active(self):
        return self.is_element_visible(LC.DRIVER_IMAGE)

    @step('Получения рейтинга водителя')
    def get_driver_rating(self):
        return self.get_text(LC.DRIVER_RATING)

    @step('Получение имени водителя')
    def get_driver_name(self):
        return self.get_text(LC.DRIVER_NAME)

    @step('Получение текста кнопки отмены заказа')
    def get_cancel_button_text(self):
        return self.get_text(LC.CANCEL_BUTTON_TEXT)

    @step('Получение текста кнопки дейтальной информации')
    def get_details_button_text(self):
        return self.get_text(LC.DETAILS_BUTTON_TEXT)

    @step('Клик на кнопку отмены заказа')
    def click_cancel_button(self):
        self.click_js(LC.CANCEL_BUTTON)
        return self

    @step('Клик на кнопку детальной информации')
    def click_detail_info_button(self):
        self.click_js(LC.DETAILS_BUTTON)
        return self

    @step('Получение цены из детальной информации заказа')
    def get_detial_price(self):
        return self.get_text(LC.PRICE)

    @step('Проверка отображения изображения автомобиля')
    def is_car_image_active(self):
        return self.is_element_visible(LC.CAR_IMAGE)

    @step('Получение текста номера автомобиля')
    def get_text_car_number(self):
        return self.get_text(LC.CAR_NUMBER)