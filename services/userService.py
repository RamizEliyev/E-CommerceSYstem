from repositories.jsonRepo import JsonRepository


class UserService:

    def __init__(self):
        self.users = JsonRepository("database/users.json")

    def get_all_users(self):
        return self.users.get_all()

    def get_user(self, user_id):
        return self.users.get_by_id(user_id)

    def get_all_customers(self):

        users = self.users.get_all()
        customers = []

        for user in users:
            if user["role"] == "customer":
                customers.append(user)

        return customers

    def block_user(self, user_id):

        user = self.users.get_by_id(user_id)

        if user is None:
            print("İstifadəçi tapilmadi!")
            return False

        if user["role"] == "admin":
            print("Admin hesabini bloklamaq olmaz!")
            return False

        if user.get("is_blocked", False):
            print("Bu istifadəçi artiq bloklanib!")
            return False

        result = self.users.update(user_id, {
            "is_blocked": True
        })

        if result:
            print("İstifadəçi bloklandi!")

        return result

    def unblock_user(self, user_id):

        user = self.users.get_by_id(user_id)

        if user is None:
            print("İstifadəçi tapilmadi!")
            return False

        if not user.get("is_blocked", False):
            print("Bu istifadəçi bloklanmayib!")
            return False

        result = self.users.update(user_id, {
            "is_blocked": False
        })

        if result:
            print("İstifadəçi blokdan çixarildi!")

        return result

    def delete_user(self, user_id):

        user = self.users.get_by_id(user_id)

        if user is None:
            print("İstifadəçi tapilmadi!")
            return False

        if user["role"] == "admin":
            print("Admin hesabini silmək olmaz!")
            return False

        result = self.users.delete(user_id)

        if result:
            print("İstifadəçi uğurla silindi!")

        return result
