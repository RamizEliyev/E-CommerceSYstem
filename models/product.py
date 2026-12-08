class Product:

    def __init__(self, id, name, description, price, stock, category_id):
        self.id = id
        self.name = name
        self.description = description
        self.__price = price
        self.__stock = stock
        self.category_id = category_id

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Qiymət 0-dan böyük olmalidir!")

    def get_stock(self):
        return self.__stock

    def set_stock(self, stock):
        if stock >= 0:
            self.__stock = stock
        else:
            print("Məhsul sayi mənfi ola bilməz!")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "price": self.__price,
            "stock": self.__stock,
            "category_id": self.category_id
        }
