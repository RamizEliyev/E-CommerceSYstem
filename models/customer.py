from models.user import User


class Customer(User):

    def __init__(self, id, name, surname, email, password):
        super().__init__(id, name, surname, email, password)

        self.cart = None

    def get_dashboard(self):
        return "Customer Dashboard"
