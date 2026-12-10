class Cart:

    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = []

    def add_item(self, product_id, quantity):
        for item in self.items:
            if item["product_id"] == product_id:
                item["quantity"] += quantity
                return

        self.items.append({
            "product_id": product_id,
            "quantity": quantity
        })

    def remove_item(self, product_id):
        for item in self.items:
            if item["product_id"] == product_id:
                self.items.remove(item)
                return True

        return False

    def clear(self):
        self.items = []

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "items": self.items
        }

    def __init__(self, customer_id):
        self.customer_id = customer_id
        self.items = []

    def add_item(self, product_id, quantity):
        for item in self.items:
            if item["product_id"] == product_id:
                item["quantity"] += quantity
                return

        self.items.append({
            "product_id": product_id,
            "quantity": quantity
        })

    def remove_item(self, product_id):
        for item in self.items:
            if item["product_id"] == product_id:
                self.items.remove(item)
                return True

        return False

    def clear(self):
        self.items = []

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "items": self.items
        }
