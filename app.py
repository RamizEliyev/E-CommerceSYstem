from exceptions.customExceptions import ECommerceException
from models.admin import Admin
from models.customer import Customer
from services.authService import AuthService
from services.cartService import CartService
from services.categoryService import CategoryService
from services.orderService import OrderService
from services.productService import ProductService
from services.userService import UserService
from utils.helpers import (
    show_error,
    show_header,
    show_menu,
    show_products,
    show_success,
)
from utils.validators import Validator


class ECommerceApp:

    def __init__(self):
        self.auth_service = AuthService()
        self.product_service = ProductService()
        self.category_service = CategoryService()
        self.cart_service = CartService()
        self.order_service = OrderService()
        self.user_service = UserService()
        self.current_user = None

    def build_user_instance(self, user_data: dict):
        role = user_data.get("role", "customer")
        if role == "admin":
            user_obj = Admin(
                id=user_data["id"],
                name=user_data["name"],
                surname=user_data["surname"],
                email=user_data["email"],
                password="",
            )
        else:
            user_obj = Customer(
                id=user_data["id"],
                name=user_data["name"],
                surname=user_data["surname"],
                email=user_data["email"],
                password="",
            )
        user_obj.is_blocked = user_data.get("is_blocked", False)
        user_obj.created_at = user_data.get("created_at", user_obj.created_at)
        return user_obj

    def run(self):
        while True:
            show_header("E-COMMERCE MANAGEMENT SYSTEM")
            show_menu([
                "1. Daxil ol (Login)",
                "2. Qeydiyyatdan keç (Register)",
                "3. Məhsullara bax",
                "0. Çıxış",
            ])
            choice = input("Seçiminiz: ").strip()

            try:
                if choice == "1":
                    self.handle_login()
                elif choice == "2":
                    self.handle_register()
                elif choice == "3":
                    show_products(self.product_service.get_all_products())
                elif choice == "0":
                    show_success("Proqramdan çıxış edildi.")
                    break
                else:
                    show_error("Yanlış seçim! Zəhmət olmasa 0-3 aralığında rəqəm daxil edin.")
            except ECommerceException as exc:
                show_error(str(exc))
            except ValueError as exc:
                show_error(f"Dəyər xətası: {exc}")

    def handle_register(self):
        show_header("QEYDİYYAT")
        name = input("Ad: ").strip()
        surname = input("Soyad: ").strip()
        email = input("Email: ").strip()
        password = input("Şifrə: ").strip()
        confirm = input("Şifrə təsdiqi: ").strip()

        if not Validator.validate_name(name) or not Validator.validate_name(surname):
            show_error("Ad və soyad boş ola bilməz!")
            return

        if password != confirm:
            show_error("Şifrələr uyğun gəlmir!")
            return

        self.auth_service.register(name, surname, email, password)

    def handle_login(self):
        show_header("SİSTEMƏ GİRİŞ")
        email = input("Email: ").strip()
        password = input("Şifrə: ").strip()

        user_data = self.auth_service.login(email, password)
        if not user_data:
            return

        self.current_user = self.build_user_instance(user_data)
        show_success(f"{self.current_user.get_dashboard()} açıldı: {self.current_user.get_full_name()}")

        if self.current_user.role == "admin":
            self.admin_menu()
        else:
            self.customer_menu()

    def admin_menu(self):
        while True:
            show_header("ADMIN PANEL")
            show_menu([
                "1. Kateqoriya əlavə et",
                "2. Kateqoriyalara bax",
                "3. Məhsul əlavə et",
                "4. Məhsullara bax",
                "5. Bütün sifarişlərə bax",
                "6. Sifariş statusunu yenilə",
                "7. Müştərilərə bax",
                "8. İstifadəçini blokla / Blokdan çıxar",
                "0. Hesabdan çıx (Logout)",
            ])
            choice = input("Seçiminiz: ").strip()

            if choice == "1":
                name = input("Kateqoriya adı: ").strip()
                description = input("Təsvir: ").strip()
                self.category_service.add_category(name, description)
            elif choice == "2":
                categories = self.category_service.get_all_categories()
                if not categories:
                    show_error("Kateqoriya tapılmadı!")
                else:
                    for cat in categories:
                        print(f"[{cat['id']}] {cat['name']} - {cat.get('description', '')}")
            elif choice == "3":
                self.handle_add_product()
            elif choice == "4":
                show_products(self.product_service.get_all_products())
            elif choice == "5":
                self.show_orders_list(self.order_service.get_all_orders())
            elif choice == "6":
                order_id = input("Sifariş ID: ").strip()
                new_status = input("Yeni status (Gözləyir / Təsdiqləndi / Göndərildi / Tamamlandi): ").strip()
                self.order_service.update_order_status(order_id, new_status)
            elif choice == "7":
                customers = self.user_service.get_all_customers()
                if not customers:
                    show_error("Müştəri tapılmadı!")
                else:
                    for cust in customers:
                        status = "Bloklanıb" if cust.get("is_blocked") else "Aktiv"
                        print(f"[{cust['id']}] {cust['name']} {cust['surname']} | {cust['email']} | {status}")
            elif choice == "8":
                user_id = input("İstifadəçi ID: ").strip()
                action = input("1 - Blokla, 2 - Blokdan çıxar: ").strip()
                if action == "1":
                    self.user_service.block_user(user_id)
                elif action == "2":
                    self.user_service.unblock_user(user_id)
                else:
                    show_error("Yanlış seçim!")
            elif choice == "0":
                self.current_user = None
                show_success("Hesabdan çıxış edildi.")
                break
            else:
                show_error("Yanlış seçim!")

    def handle_add_product(self):
        categories = self.category_service.get_all_categories()
        if not categories:
            show_error("Əvvəlcə ən azı bir kateqoriya əlavə edin!")
            return

        print("Mövcud kateqoriyalar:")
        for cat in categories:
            print(f"  ID: {cat['id']} -> {cat['name']}")

        name = input("Məhsulun adı: ").strip()
        description = input("Təsvir: ").strip()
        price_raw = input("Qiymət: ").strip()
        stock_raw = input("Anbar sayı: ").strip()
        category_id_raw = input("Kateqoriya ID: ").strip()

        if not Validator.validate_price(price_raw):
            show_error("Qiymət 0-dan böyük rəqəm olmalıdır!")
            return

        if not Validator.validate_stock(stock_raw):
            show_error("Anbar sayı 0 və ya ondan böyük tam ədəd olmalıdır!")
            return

        try:
            category_id = int(category_id_raw)
        except ValueError:
            show_error("Kateqoriya ID tam ədəd olmalıdır!")
            return

        if not any(str(c["id"]) == str(category_id) for c in categories):
            show_error(f"ID-si {category_id} olan kateqoriya tapılmadı!")
            return

        self.product_service.add_product(
            name=name,
            description=description,
            price=float(price_raw),
            stock=int(stock_raw),
            category_id=category_id,
        )

    def customer_menu(self):
        customer_id = self.current_user.id
        while True:
            show_header("MÜŞTƏRİ PANELİ")
            show_menu([
                "1. Məhsullara bax",
                "2. Səbətə məhsul əlavə et",
                "3. Səbətimə bax",
                "4. Səbətdən məhsul sil",
                "5. Səbəti boşalt",
                "6. Sifariş yarat (Checkout)",
                "7. Sifarişlərimə bax",
                "8. Sifarişi ləğv et",
                "0. Hesabdan çıx (Logout)",
            ])
            choice = input("Seçiminiz: ").strip()

            if choice == "1":
                show_products(self.product_service.get_all_products())
            elif choice == "2":
                product_id = input("Məhsul ID: ").strip()
                qty_raw = input("Miqdar: ").strip()
                if not Validator.validate_quantity(qty_raw):
                    show_error("Miqdar 0-dan böyük tam ədəd olmalıdır!")
                    continue
                self.cart_service.add_to_cart(customer_id, product_id, int(qty_raw))
            elif choice == "3":
                self.show_customer_cart(customer_id)
            elif choice == "4":
                product_id = input("Silinəcək məhsul ID: ").strip()
                self.cart_service.remove_from_cart(customer_id, product_id)
            elif choice == "5":
                self.cart_service.clear_cart(customer_id)
            elif choice == "6":
                self.order_service.create_order(customer_id)
            elif choice == "7":
                self.show_orders_list(self.order_service.get_customer_orders(customer_id))
            elif choice == "8":
                order_id = input("Ləğv ediləcək sifariş ID: ").strip()
                self.order_service.cancel_order(order_id, customer_id)
            elif choice == "0":
                self.current_user = None
                show_success("Hesabdan çıxış edildi.")
                break
            else:
                show_error("Yanlış seçim!")

    def show_customer_cart(self, customer_id):
        cart = self.cart_service.get_cart(customer_id)
        items = cart.get("items", [])
        if not items:
            show_error("Səbətiniz boşdur!")
            return

        print("\n--- SƏBƏTİNİZ ---")
        grand_total = 0
        for item in items:
            product = self.product_service.get_product(item["product_id"])
            name = product["name"] if product else f"Məhsul #{item['product_id']}"
            price = product["price"] if product else 0
            line_total = price * item["quantity"]
            grand_total += line_total
            print(f"ID: {item['product_id']} | {name} | Qiymət: {price} | Say: {item['quantity']} | Cəm: {line_total}")
        print(f"Ümumi səbət məbləği: {grand_total}")

    def show_orders_list(self, orders: list):
        if not orders:
            show_error("Sifariş tapılmadı!")
            return

        for order in orders:
            print("-" * 40)
            print(
                f"Sifariş #{order['id']} | Müştəri ID: {order['customer_id']} | "
                f"Status: {order['status']} | Məbləğ: {order['total']} | Tarix: {order['created_at']}"
            )
            for item in order.get("items", []):
                print(
                    f"   - {item['product_name']} (ID: {item['product_id']}): "
                    f"{item['quantity']} x {item['price']} = {item['total']}"
                )


if __name__ == "__main__":
    app = ECommerceApp()
    app.run()