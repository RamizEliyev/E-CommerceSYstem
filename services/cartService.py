from repositories.jsonRepo import JsonRepository


class CartService:

    def __init__(self):
        self.carts = JsonRepository("database/carts.json")
        self.products = JsonRepository("database/products.json")

    def get_cart(self, customer_id):

        carts = self.carts.get_all()

        for cart in carts:
            if str(cart["customer_id"]) == str(customer_id):
                return cart

        new_cart = {
            "id": customer_id,
            "customer_id": customer_id,
            "items": []
        }

        self.carts.add(new_cart)
        return new_cart

    def add_to_cart(self, customer_id, product_id, quantity):

        if quantity <= 0:
            print("Məhsul sayi 0-dan böyük olmalidir!")
            return False

        product = self.products.get_by_id(product_id)

        if product is None:
            print("Məhsul tapilmadi!")
            return False

        if product["stock"] < quantity:
            print("Anbarda kifayət qədər məhsul yoxdur!")
            return False

        cart = self.get_cart(customer_id)

        for item in cart["items"]:
            if str(item["product_id"]) == str(product_id):

                if item["quantity"] + quantity > product["stock"]:
                    print("Anbarda kifayət qədər məhsul yoxdur!")
                    return False

                item["quantity"] += quantity

                self.carts.update(customer_id, cart)

                print("Məhsulun sayi artirildi!")
                return True

        cart["items"].append({
            "product_id": product_id,
            "quantity": quantity
        })

        self.carts.update(customer_id, cart)

        print("Məhsul səbətə əlavə edildi!")
        return True

    def remove_from_cart(self, customer_id, product_id):

        cart = self.get_cart(customer_id)

        for item in cart["items"]:
            if str(item["product_id"]) == str(product_id):

                cart["items"].remove(item)

                self.carts.update(customer_id, cart)

                print("Məhsul səbətdən silindi!")
                return True

        print("Məhsul səbətdə tapilmadi!")
        return False

    def clear_cart(self, customer_id):

        cart = self.get_cart(customer_id)
        cart["items"] = []

        self.carts.update(customer_id, cart)

        print("Səbət boşaldildi!")
        return True
