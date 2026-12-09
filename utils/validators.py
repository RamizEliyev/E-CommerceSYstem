import re


class Validator:

    @staticmethod
    def validate_name(name):

        if not name or not name.strip():
            return False

        return True

    @staticmethod
    def validate_email(email):

        if not email:
            return False

        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        return re.match(pattern, email.strip()) is not None

    @staticmethod
    def validate_password(password):

        if not password or len(password) < 8:
            return False

        if not any(char.isupper() for char in password):
            return False

        if not any(char.islower() for char in password):
            return False

        if not any(char.isdigit() for char in password):
            return False

        return True

    @staticmethod
    def validate_price(price):

        try:
            return float(price) > 0
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_stock(stock):

        try:
            return int(stock) >= 0
        except (ValueError, TypeError):
            return False

    @staticmethod
    def validate_quantity(quantity):

        try:
            return int(quantity) > 0
        except (ValueError, TypeError):
            return False



