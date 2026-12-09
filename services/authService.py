import hashlib
import secrets
from datetime import datetime

from repositories.jsonRepo import JsonRepository
from utils.validators import Validator
from utils.helpers import generate_id


class AuthService:

    def __init__(self):
        self.users = JsonRepository("database/users.json")

    def register(self, name, surname, email, password):

        if not name.strip() or not surname.strip() or not email.strip():
            print("Bütün xanalari doldurun!")
            return False

        if not Validator.validate_email(email):
            print("Email formati düzgün deyil!")
            return False

        if not Validator.validate_password(password):
            print("Parol ən azi 8 simvol, böyük hərf, kiçik hərf və rəqəm olmalidir!")
            return False

        users = self.users.get_all()

        email = email.strip().lower()

        for user in users:
            if user["email"].lower() == email:
                print("Bu email artiq qeydiyyatdan keçib!")
                return False

        salt = secrets.token_hex(16)

        hashed_password = hashlib.sha256(
            (password + salt).encode()
        ).hexdigest()

        new_user = {
            "id": generate_id(users),
            "name": name.strip(),
            "surname": surname.strip(),
            "email": email,
            "password": hashed_password,
            "salt": salt,
            "role": "customer",
            "is_blocked": False,
            "created_at": str(datetime.now().date())
        }

        self.users.add(new_user)

        print("Qeydiyyat uğurla tamamlandi!")
        return True

    def login(self, email, password):

        users = self.users.get_all()
        email = email.strip().lower()

        for user in users:

            if user["email"].lower() == email:

                if user.get("is_blocked", False):
                    print("Hesabiniz bloklanib!")
                    return False

                hashed_password = hashlib.sha256(
                    (password + user["salt"]).encode()
                ).hexdigest()

                if user["password"] == hashed_password:
                    print("Sistemə uğurla daxil oldunuz!")
                    return user

                print("Parol yanlişdir!")
                return False

        print("İstifadəçi tapilmadi!")
        return False
