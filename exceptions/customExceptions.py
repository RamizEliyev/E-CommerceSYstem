class EcommerceError(Exception):
    """Sistemin bütün xüsusi xətalari üçün əsas baza class."""


class ValidationError(EcommerceError):
    """Daxil edilən məlumat qaydalara uyğun gəlmədikdə atilir."""


class AuthorizationError(EcommerceError):
    """İstifadəçinin bu əməliyyat üçün icazəsi/rolu olmadiqda atilir."""


class UserNotFoundError(EcommerceError):
    """İstifadəçi tapilmadiqda atilir."""


class DuplicateEmailError(EcommerceError):
    """Artiq mövcud olan email ilə qeydiyyat cəhdində atilir."""


class InvalidCredentialsError(EcommerceError):
    """Email və ya şifrə yanliş olduqda atilir."""


class BlockedUserError(EcommerceError):
    """Bloklanmiş istifadəçi login olmağa çalişdiqda atilir."""


class CategoryNotFoundError(EcommerceError):
    """Kateqoriya tapilmadiqda atilir."""


class DuplicateCategoryError(EcommerceError):
    """Eyni adli kateqoriya təkrar yaradildiqda atilir."""


class CategoryHasProductsError(EcommerceError):
    """İçində məhsul olan kateqoriya silinməyə çalişildiqda atilir."""


class ProductNotFoundError(EcommerceError):
    """Məhsul tapilmadiqda atilir."""


class InsufficientStockError(EcommerceError):
    """Məhsulun stok sayi tələb olunan miqdardan az olduqda atilir."""


class EmptyCartError(EcommerceError):
    """Səbət boş olduğu halda checkout edildikdə atilir."""


class CartItemNotFoundError(EcommerceError):
    """Səbətdə göstərilən məhsul olmadiqda atilir."""


class OrderNotFoundError(EcommerceError):
    """Sifariş tapilmadiqda atilir."""


class InvalidOrderStatusTransitionError(EcommerceError):
    """Sifariş statusunun icazəsiz dəyişdirilməsinə cəhd edildikdə atilir."""


class DatabaseError(EcommerceError):
    """JSON fayl oxuma/yazma və ya format pozuntusu zamani atilir."""