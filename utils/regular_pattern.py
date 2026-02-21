import re


class Patterns:
    CAR_NUMBER = r'^[а-яё]\s\d{3}\s[а-яё]{2}$'

    @staticmethod
    def validate_car_number(number: str) -> bool:
        return bool(re.match(Patterns.CAR_NUMBER, number.lower()))