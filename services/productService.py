from repositories.jsonRepo import JsonRepository
from utils.helpers import generate_id


class ProductService:

    def __init__(self):
        self.products = JsonRepository("database/products.json")

    def add_product(self, name, description, price, stock, category_id):

        if not name.strip():
            print("Məhsulun adi boş ola bilməz!")
            return False

        if price <= 0:
            print("Qiymət 0-dan böyük olmalidir!")
            return False

        if stock < 0:
            print("Məhsul sayi mənfi ola bilməz!")
            return False

        products = self.products.get_all()

        new_product = {
            "id": generate_id(products),
            "name": name.strip(),
            "description": description,
            "price": price,
            "stock": stock,
            "category_id": category_id
        }

        self.products.add(new_product)

        print("Məhsul uğurla əlavə edildi!")
        return True

    def get_all_products(self):
        return self.products.get_all()

    def get_product(self, product_id):
        return self.products.get_by_id(product_id)

    def update_product(self, product_id, new_data):

        result = self.products.update(product_id, new_data)

        if result:
            print("Məhsul uğurla yeniləndi!")
        else:
            print("Məhsul tapilmadi!")

        return result

    def delete_product(self, product_id):

        result = self.products.delete(product_id)

        if result:
            print("Məhsul uğurla silindi!")
        else:
            print("Məhsul tapilmadi!")

        return result
