from repositories.jsonRepo import JsonRepository
from utils.helpers import generate_id


class CategoryService:

    def __init__(self):
        self.categories = JsonRepository("database/categories.json")

    def add_category(self, name, description):

        if not name.strip():
            print("Kateqoriya adi boş ola bilməz!")
            return False

        categories = self.categories.get_all()

        for category in categories:
            if category["name"].lower() == name.strip().lower():
                print("Bu kateqoriya artiq mövcuddur!")
                return False

        new_category = {
            "id": generate_id(categories),
            "name": name.strip(),
            "description": description
        }

        self.categories.add(new_category)

        print("Kateqoriya uğurla əlavə edildi!")
        return True

    def get_all_categories(self):
        return self.categories.get_all()

    def update_category(self, category_id, new_data):

        result = self.categories.update(category_id, new_data)

        if result:
            print("Kateqoriya yeniləndi!")
        else:
            print("Kateqoriya tapilmadi!")

        return result

    def delete_category(self, category_id):

        result = self.categories.delete(category_id)

        if result:
            print("Kateqoriya silindi!")
        else:
            print("Kateqoriya tapilmadi!")

        return result
