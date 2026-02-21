from enum import Enum

class RouteChoseMode(str, Enum):
    OPTIMAL = 'Оптимальный'
    FASTER = 'Быстрый'
    MINE = 'Свой'

    @classmethod
    def get_mode_list(cls) -> list[str]:
        return [mode for mode in cls]

    def __str__(self):
        return self.value

class RouteAddress(str, Enum):
    FROM = 'Хамовнический вал, 34'
    TO = 'Зубовский бульвар, 37'

    def __str__(self):
        return self.value

class TariffOptions(str, Enum):
    CAR = 'car.'
    WALK = 'walk'
    TAXI = 'taxi'
    BIKE = 'bike'
    SCOOTER = 'scooter'
    DRIVE = 'drive'

    @classmethod
    def get_tarif_options_list(cls) -> list[str]:
        return [option for option in cls]

    def __str__(self):
        return self.value

class URL(str, Enum):
    BASE_URL = 'https://ez-route.stand.praktikum-services.ru/'

class ChoseTaxiTariffMode(str, Enum):
    WORK = 'Рабочий'
    SLEEP = 'Сонный'
    HOLIDAY = 'Отпускной'
    TALK = 'Разговорчивый'
    GLAD = 'Утешительный'
    GLAM = 'Глянцевый'

    @classmethod
    def get_options_list(cls) -> list:
        return [val for val in cls]

    def __str__(self):
        return self.value

