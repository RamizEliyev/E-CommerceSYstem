from models.user import User


class Admin(User):

    def __init__(self, id, name, surname, email, password):
        super().__init__(id, name, surname, email, password, role="admin")

    def get_dashboard(self):
        return "Admin Dashboard"
