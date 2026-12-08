
import hashlib
import secrets

from repositories.jsonRepo import JsonRepository


class AuthService:

    def __init__(self):
        self.users = JsonRepository("database/users.json")

    def register(self, name, surname, email, password):

        if not name or not surname or not email:
            print("Bütün xanalari doldurun!")
            return False

        if len(password) < 8:
            print("Parol ən azi 8 simvol olmalidir!")
            return False

        if not any(char.isupper() for char in password):
            print("Parolda böyük hərf olmalidir!")
            return False

        if not any(char.islower() for char in password):
            print("Parolda kiçik hərf olmalidir!")
            return False

        if not any(char.isdigit() for char in password):
            print("Parolda rəqəm olmalidir!")
            return False

        users = self.users.get_all()

        for user in users:
            if user["email"] == email:
                print("Bu email artiq qeydiyyatdan keçib!")
                return False

        salt = secrets.token_hex(16)

        hashed_password = hashlib.sha256(
            (password + salt).encode()
        ).hexdigest()

        new_user = {
            "id": len(users) + 1,
            "name": name,
            "surname": surname,
            "email": email,
            "password": hashed_password,
            "salt": salt,
            "role": "customer",
            "is_blocked": False
        }

        self.users.add(new_user)

        print("Qeydiyyat uğurla tamamlandi!")
        return True

    def login(self, email, password):

        users = self.users.get_all()

        for user in users:
            if user["email"] == email:

                if user["is_blocked"]:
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
