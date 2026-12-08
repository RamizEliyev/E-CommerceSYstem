from datetime import datetime


class Order:

    def __init__(self, id, customer_id, items):
        self.id = id
        self.customer_id = customer_id
        self.items = items
        self.status = "Gözləyir"
        self.created_at = str(datetime.now())

    def get_total(self):
        total = 0

        for item in self.items:
            total += item.get_total()

        return total

    def update_status(self, new_status):
        self.status = new_status

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer_id,
            "items": [item.to_dict() for item in self.items],
            "total": self.get_total(),
            "status": self.status,
            "created_at": self.created_at
        }
