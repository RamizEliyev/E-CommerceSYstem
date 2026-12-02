from admin import Admin
from user import User

class Customer(User):
    def __init__(self, id, name, surname, email, password, role, createdAt):
        super().__init__(id, name, surname, email, password, role, createdAt)

    def viewProducts():
        pass

    def searchProducts():
        pass

    def addToCart():
        pass

    def removeFromCard():
        pass

    def checkOut
    pass