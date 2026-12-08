
from datetime import datetime
import hashlib
import secrets


class User:

    def __init__(self, id, name, surname, email, password, role="customer"):
        self.id = id
        self.name = name
        self.surname = surname
        self.email = email
        self.role = role
        self.created_at = str(datetime.now())
        self.is_blocked = False

        self.__salt = secrets.token_hex(16)
        self.__password = self.hash_password(password)

    def hash_password(self, password):
        return hashlib.sha256(
            (password + self.__salt).encode()
        ).hexdigest()

    def check_password(self, password):
        return self.__password == self.hash_password(password)

    def change_password(self, new_password):
        self.__salt = secrets.token_hex(16)
        self.__password = self.hash_password(new_password)

    def get_full_name(self):
        return f"{self.name} {self.surname}"

    def get_profile(self):
        return {
            "id": self.id,
            "name": self.name,
            "surname": self.surname,
            "email": self.email,
            "role": self.role
        }

    def get_dashboard(self):
        return "User Dashboard"
