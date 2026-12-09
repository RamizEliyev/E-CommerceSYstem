import re


class Validator:

    @staticmethod
    def validate_name(name):

        if not name or not name.strip():
            return False

        return True

    @staticmethod
    def validate_email(email):

        pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        if re.match(pattern, email):
            return True

        return False

    @staticmethod
    def validate_password(password):

        if len(password) < 8:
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
