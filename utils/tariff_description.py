from enum import Enum

class DescriptionsTariff:
    @staticmethod
    def get_tariff_descr(name: str):
        _map = {
            'Рабочий': WorkTariff,
            'Сонный': SleepTariff,
            'Отпускной': HolidayTariff,
            'Разговорчивый': TalkTariff,
            'Утешительный': GladTariff,
            'Глянцевый': GlamTariff
        }

        return _map.get(name)

class WorkTariff(str, Enum):
    TITLE = 'Рабочий'
    DESCR = 'Для деловых особ, которых отвлекают'

    def __str__(self):
        return self.value

class SleepTariff(str, Enum):
    TITLE = 'Сонный'
    DESCR = 'Для тех, кто не выспался'

    def __str__(self):
        return self.value

class HolidayTariff(str, Enum):
    TITLE = 'Отпускной'
    DESCR = 'Если пришла пора отдохнуть'

    def __str__(self):
        return self.value

class TalkTariff(str, Enum):
    TITLE = 'Разговорчивый'
    DESCR = 'Если мысли не выходят из головы'

    def __str__(self):
        return self.value

class GladTariff(str, Enum):
    TITLE = 'Утешительный'
    DESCR = 'Если хочется свернуться калачиком'

    def __str__(self):
        return self.value

class GlamTariff(str, Enum):
    TITLE = 'Глянцевый'
    DESCR = 'Если нужно блистать'

    def __str__(self):
        return self.value

class TariffField(str, Enum):
    PHONE = 'Телефон'
    PAYMENT = 'Способ оплаты'
    COMMENT = 'Комментарий водителю...'
    REQUIREMENT = 'Требования к заказу'
    BUTTON_TEXT = 'Ввести номер и заказать'


    @classmethod
    def get_info_dict(cls):
        return {k: v.value for k, v in cls.__members__.items()}


    def __str__(self):
        return self.value