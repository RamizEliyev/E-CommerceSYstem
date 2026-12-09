
from datetime import datetime

from repositories.jsonRepo import JsonRepository
from utils.helpers import generate_id


class OrderService:

    def __init__(self):
        self.orders = JsonRepository("database/orders.json")
        self.carts = JsonRepository("database/carts.json")
        self.products = JsonRepository("database/products.json")

    def create_order(self, customer_id):

        cart = None

        for item in self.carts.get_all():
            if str(item["customer_id"]) == str(customer_id):
                cart = item
                break

        if cart is None or not cart["items"]:
            print("Səbət boşdur!")
            return False

        products = self.products.get_all()
        order_items = []
        total = 0

        for cart_item in cart["items"]:

            product = None

            for p in products:
                if str(p["id"]) == str(cart_item["product_id"]):
                    product = p
                    break

            if product is None:
                print("Məhsul tapilmadi!")
                return False

            quantity = cart_item["quantity"]

            if product["stock"] < quantity:
                print("Anbarda kifayət qədər məhsul yoxdur!")
                return False

            item_total = product["price"] * quantity
            total += item_total

            order_items.append({
                "product_id": product["id"],
                "product_name": product["name"],
                "price": product["price"],
                "quantity": quantity,
                "total": item_total
            })

        for order_item in order_items:
            for product in products:
                if str(product["id"]) == str(order_item["product_id"]):
                    product["stock"] -= order_item["quantity"]
                    break

        self.products.write(products)

        orders = self.orders.get_all()

        new_order = {
            "id": generate_id(orders),
            "customer_id": customer_id,
            "items": order_items,
            "total": total,
            "status": "Gözləyir",
            "created_at": str(datetime.now())
        }

        self.orders.add(new_order)

        cart["items"] = []
        self.carts.update(customer_id, cart)

        print("Sifariş uğurla yaradıldı!")
        print("Ümumi məbləğ:", total)

        return new_order

    def get_customer_orders(self, customer_id):

        orders = self.orders.get_all()
        customer_orders = []

        for order in orders:
            if str(order["customer_id"]) == str(customer_id):
                customer_orders.append(order)

        return customer_orders

    def get_all_orders(self):
        return self.orders.get_all()

    def update_order_status(self, order_id, new_status):

        allowed_statuses = [
            "Gözləyir",
            "Təsdiqləndi",
            "Göndərildi",
            "Tamamlandi"
        ]

        if new_status not in allowed_statuses:
            print("Yanliş sifariş statusu!")
            return False

        order = self.orders.get_by_id(order_id)

        if order is None:
            print("Sifariş tapilmadi!")
            return False

        if order["status"] == "Ləğv edildi":
            print("Ləğv edilmiş sifarişin statusu dəyişdirilə bilməz!")
            return False

        result = self.orders.update(order_id, {
            "status": new_status
        })

        if result:
            print("Sifariş statusu yeniləndi!")

        return result

    def cancel_order(self, order_id, customer_id):

        order = self.orders.get_by_id(order_id)

        if order is None:
            print("Sifariş tapilmadi!")
            return False

        if str(order["customer_id"]) != str(customer_id):
            print("Bu sifarişi ləğv etmək icazəniz yoxdur!")
            return False

        if order["status"] == "Ləğv edildi":
            print("Bu sifariş artiq ləğv edilib!")
            return False

        if order["status"] in ["Göndərildi", "Tamamlandi"]:
            print("Göndərilmiş və tamamlanmiş sifariş ləğv edilə bilməz!")
            return False

        products = self.products.get_all()

        for item in order["items"]:
            for product in products:
                if str(product["id"]) == str(item["product_id"]):
                    product["stock"] += item["quantity"]
                    break

        self.products.write(products)

        self.orders.update(order_id, {
            "status": "Ləğv edildi"
        })

        print("Sifariş ləğv edildi!")
        return True
