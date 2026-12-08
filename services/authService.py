import hashlib
import secrets

from repositories.jsonRepo import JsonRepo





class AuthService:

    def __init__(self):
        self.users = JsonRepo("database/users.json")

    def register(self, name, surname, email, password):

        users = self.users.get_all()

        for user in users:
            if user["email"] == email:
                print("Bu email artıq qeydiyyatdan keçib!")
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
