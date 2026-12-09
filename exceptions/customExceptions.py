class ECommerceException(Exception):
    pass


class UserNotFoundError(ECommerceException):
    pass


class InvalidEmailError(ECommerceException):
    pass


class InvalidPasswordError(ECommerceException):
    pass


class ProductNotFoundError(ECommerceException):
    pass


class InsufficientStockError(ECommerceException):
    pass


class EmptyCartError(ECommerceException):
    pass


class OrderNotFoundError(ECommerceException):
    pass


class PermissionDeniedError(ECommerceException):
    pass
