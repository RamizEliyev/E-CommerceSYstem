
from repositories.jsonRepo import JsonRepository

from services.authService import AuthService
from services.productService import ProductService
from services.categoryService import CategoryService
from services.cartService import CartService
from services.orderService import OrderService
from services.userService import UserService

from utils.validators import Validator
from utils.helpers import generate_id, show_products

import hashlib
import secrets
from datetime import datetime


auth_service = AuthService()
product_service = ProductService()
category_service = CategoryService()
cart_service = CartService()
order_service = OrderService()
user_service = UserService()


# Daxil edilən rəqəmi yoxlayır
def get_int(message):

    try:
        return int(input(message))
    except ValueError:
        print("Düzgün rəqəm daxil edin!")
        return None


# Admin və ilkin məlumatları yaradır
def seed_data():

    users_repo = JsonRepository("database/users.json")
    categories_repo = JsonRepository("database/categories.json")
    products_repo = JsonRepository("database/products.json")

    users = users_repo.get_all()

    admin_exists = False

    for user in users:
        if user["role"] == "admin":
            admin_exists = True
            break

    if not admin_exists:

        salt = secrets.token_hex(16)

        password = hashlib.sha256(
            ("Admin123" + salt).encode()
        ).hexdigest()

        admin = {
            "id": generate_id(users),
            "name": "Admin",
            "surname": "Admin",
            "email": "admin@example.com",
            "password": password,
            "salt": salt,
            "role": "admin",
            "is_blocked": False,
            "created_at": str(datetime.now().date())
        }

        users_repo.add(admin)

        print("İlkin Admin hesabi yaradildi!")
        print("Email: admin@example.com")
        print("Parol: Admin123")

    categories = categories_repo.get_all()

    if not categories:

        sample_categories = [
            {"id": 1, "name": "Elektronika", "description": "Elektronika məhsullari"},
            {"id": 2, "name": "Geyim", "description": "Geyim məhsullari"},
            {"id": 3, "name": "Kitab", "description": "Kitablar"},
            {"id": 4, "name": "Ev əşyalari", "description": "Ev üçün məhsullar"},
            {"id": 5, "name": "Aksesuar", "description": "Müxtəlif aksesuarlar"}
        ]

        categories_repo.write(sample_categories)

    products = products_repo.get_all()

    if not products:

        sample_products = [
            {"id": 1, "name": "Telefon", "description": "Smartfon", "price": 1200, "stock": 10, "category_id": 1},
            {"id": 2, "name": "Noutbuk", "description": "Laptop", "price": 2200, "stock": 5, "category_id": 1},
            {"id": 3, "name": "Qulaqliq", "description": "Bluetooth qulaqliq", "price": 100, "stock": 20, "category_id": 1},
            {"id": 4, "name": "Monitor", "description": "Komputer monitoru", "price": 450, "stock": 8, "category_id": 1},
            {"id": 5, "name": "Klaviatura", "description": "Mexaniki klaviatura", "price": 80, "stock": 15, "category_id": 1},
            {"id": 6, "name": "Köynək", "description": "Kişi köynəyi", "price": 35, "stock": 20, "category_id": 2},
            {"id": 7, "name": "Şalvar", "description": "Gündəlik şalvar", "price": 60, "stock": 15, "category_id": 2},
            {"id": 8, "name": "Gödəkçə", "description": "Qiş gödəkçəsi", "price": 150, "stock": 8, "category_id": 2},
            {"id": 9, "name": "Python kitabi", "description": "Python proqramlasdirma", "price": 40, "stock": 12, "category_id": 3},
            {"id": 10, "name": "Alqoritmlər", "description": "Alqoritmlər kitabi", "price": 30, "stock": 10, "category_id": 3},
            {"id": 11, "name": "Masa lampasi", "description": "LED lampa", "price": 25, "stock": 15, "category_id": 4},
            {"id": 12, "name": "Stul", "description": "Ofis stulu", "price": 180, "stock": 6, "category_id": 4},
            {"id": 13, "name": "Saat", "description": "Qol saati", "price": 90, "stock": 10, "category_id": 5},
            {"id": 14, "name": "Çanta", "description": "Gündəlik çanta", "price": 70, "stock": 12, "category_id": 5},
            {"id": 15, "name": "Eynək", "description": "Günəş eynəyi", "price": 55, "stock": 9, "category_id": 5}
        ]

        products_repo.write(sample_products)


# Admin paneli
def admin_panel(user):

    while True:

        print("\n========== ADMIN PANELİ ==========")
        print("1. Bütün məhsullari göstər")
        print("2. Məhsul əlavə et")
        print("3. Məhsulu yenilə")
        print("4. Məhsulu sil")
        print("5. Kateqoriyalari göstər")
        print("6. Kateqoriya əlavə et")
        print("7. Kateqoriyani yenilə")
        print("8. Kateqoriyani sil")
        print("9. Bütün sifarişləri göstər")
        print("10. Sifariş statusunu dəyiş")
        print("11. Müştəriləri göstər")
        print("12. Müştərini blokla")
        print("13. Müştərinin blokunu aç")
        print("14. Statistikalar")
        print("0. Çixiş")

        choice = input("Seçiminiz: ")

        if choice == "1":
            show_products(product_service.get_all_products())

        elif choice == "2":

            name = input("Məhsulun adi: ")
            description = input("Təsviri: ")

            try:
                price = float(input("Qiyməti: "))
                stock = int(input("Anbar sayi: "))
                category_id = int(input("Kateqoriya ID: "))
            except ValueError:
                print("Qiymət, say və ID rəqəm olmalidir!")
                continue

            categories = category_service.get_all_categories()

            if not any(str(c["id"]) == str(category_id) for c in categories):
                print("Kateqoriya tapilmadi!")
                continue

            product_service.add_product(
                name, description, price, stock, category_id
            )

        elif choice == "3":

            product_id = get_int("Məhsul ID: ")

            if product_id is None:
                continue

            product = product_service.get_product(product_id)

            if product is None:
                print("Məhsul tapilmadi!")
                continue

            name = input("Yeni ad: ")
            description = input("Yeni təsvir: ")

            try:
                price = float(input("Yeni qiymət: "))
                stock = int(input("Yeni anbar sayi: "))
            except ValueError:
                print("Qiymət və say rəqəm olmalidir!")
                continue

            if not Validator.validate_price(price):
                print("Qiymət 0-dan böyük olmalidir!")
                continue

            if not Validator.validate_stock(stock):
                print("Anbar sayi mənfi ola bilməz!")
                continue

            product_service.update_product(product_id, {
                "name": name,
                "description": description,
                "price": price,
                "stock": stock
            })

        elif choice == "4":

            product_id = get_int("Silinəcək məhsulun ID-si: ")

            if product_id is not None:
                product_service.delete_product(product_id)

        elif choice == "5":

            categories = category_service.get_all_categories()

            for category in categories:
                print(category)

        elif choice == "6":

            name = input("Kateqoriya adi: ")
            description = input("Təsviri: ")

            category_service.add_category(name, description)

        elif choice == "7":

            category_id = get_int("Kateqoriya ID: ")

            if category_id is None:
                continue

            name = input("Yeni ad: ")
            description = input("Yeni təsvir: ")

            category_service.update_category(category_id, {
                "name": name,
                "description": description
            })

        elif choice == "8":

            category_id = get_int("Silinəcək kateqoriyanin ID-si: ")

            if category_id is not None:
                category_service.delete_category(category_id)

        elif choice == "9":

            orders = order_service.get_all_orders()

            if not orders:
                print("Hələ sifariş yoxdur!")

            for order in orders:
                print(order)

        elif choice == "10":

            order_id = get_int("Sifariş ID: ")

            if order_id is None:
                continue

            print("Statuslar: Gözləyir, Təsdiqləndi, Göndərildi, Tamamlandi, Ləğv edildi")
            status = input("Yeni status: ")

            order_service.update_order_status(order_id, status)

        elif choice == "11":

            customers = user_service.get_all_customers()

            for customer in customers:
                print(
                    customer["id"],
                    customer["name"],
                    customer["surname"],
                    customer["email"],
                    "Bloklanib" if customer["is_blocked"] else "Aktiv"
                )

        elif choice == "12":

            user_id = get_int("Bloklanacaq müştərinin ID-si: ")

            if user_id is not None:
                user_service.block_user(user_id)

        elif choice == "13":

            user_id = get_int("Blokdan çixarilacaq müştərinin ID-si: ")

            if user_id is not None:
                user_service.unblock_user(user_id)

        elif choice == "14":

            products = product_service.get_all_products()
            customers = user_service.get_all_customers()
            orders = order_service.get_all_orders()

            print("Məhsullarin sayi:", len(products))
            print("Müştərilərin sayi:", len(customers))
            print("Sifarişlərin sayi:", len(orders))

            total = 0

            for order in orders:
                if order["status"] != "Ləğv edildi":
                    total += order["total"]

            print("Ümumi sifariş məbləği:", total)

        elif choice == "0":
            print("Admin panelindən çixiş edildi!")
            break

        else:
            print("Yanliş seçim!")


# Customer paneli
def customer_panel(user):

    while True:

        print("\n========== MÜŞTƏRİ PANELİ ==========")
        print("1. Bütün məhsullari göstər")
        print("2. Məhsul axtar")
        print("3. Kateqoriyalari göstər")
        print("4. Səbətə məhsul əlavə et")
        print("5. Səbətə bax")
        print("6. Səbətdən məhsul sil")
        print("7. Səbəti boşalt")
        print("8. Sifarişi tamamla")
        print("9. Sifarişlərim")
        print("10. Sifarişi ləğv et")
        print("11. Profilim")
        print("0. Çixiş")

        choice = input("Seçiminiz: ")

        if choice == "1":
            show_products(product_service.get_all_products())

        elif choice == "2":

            keyword = input("Axtarış sözü: ").lower()

            products = product_service.get_all_products()

            found = [
                product for product in products
                if keyword in product["name"].lower()
            ]

            show_products(found)

        elif choice == "3":

            categories = category_service.get_all_categories()

            for category in categories:
                print(category)

        elif choice == "4":

            product_id = get_int("Məhsul ID: ")
            quantity = get_int("Məhsul sayi: ")

            if product_id is not None and quantity is not None:
                cart_service.add_to_cart(
                    user["id"], product_id, quantity
                )

        elif choice == "5":

            cart = cart_service.get_cart(user["id"])
            total = 0

            if not cart["items"]:
                print("Səbət boşdur!")

            for item in cart["items"]:

                product = product_service.get_product(item["product_id"])

                if product:
                    item_total = product["price"] * item["quantity"]
                    total += item_total

                    print(
                        product["name"],
                        "| Say:", item["quantity"],
                        "| Məbləğ:", item_total
                    )

            print("Ümumi məbləğ:", total)

        elif choice == "6":

            product_id = get_int("Silinəcək məhsulun ID-si: ")

            if product_id is not None:
                cart_service.remove_from_cart(user["id"], product_id)

        elif choice == "7":
            cart_service.clear_cart(user["id"])

        elif choice == "8":
            order_service.create_order(user["id"])

        elif choice == "9":

            orders = order_service.get_customer_orders(user["id"])

            if not orders:
                print("Sifarişiniz yoxdur!")

            for order in orders:
                print(order)

        elif choice == "10":

            order_id = get_int("Ləğv ediləcək sifarişin ID-si: ")

            if order_id is not None:
                order_service.cancel_order(order_id, user["id"])

        elif choice == "11":

            print("Ad:", user["name"])
            print("Soyad:", user["surname"])
            print("Email:", user["email"])
            print("Rol:", user["role"])
            print("Qeydiyyat tarixi:", user.get("created_at", "Məlumat yoxdur"))

        elif choice == "0":
            print("Müştəri panelindən çixiş edildi!")
            break

        else:
            print("Yanliş seçim!")


# Qeydiyyat
def register():

    print("\n========== QEYDİYYAT ==========")

    name = input("Ad: ")
    surname = input("Soyad: ")
    email = input("Email: ")
    password = input("Parol: ")
    confirm_password = input("Parolu təkrar daxil edin: ")

    if not Validator.validate_name(name):
        print("Ad boş ola bilməz!")
        return

    if not Validator.validate_name(surname):
        print("Soyad boş ola bilməz!")
        return

    if not Validator.validate_email(email):
        print("Email formati düzgün deyil!")
        return

    if not Validator.validate_password(password):
        print("Parol ən azi 8 simvol, böyük hərf, kiçik hərf və rəqəm olmalidir!")
        return

    if password != confirm_password:
        print("Parollar uyğun gəlmir!")
        return

    auth_service.register(name, surname, email, password)


# Giriş
def login():

    print("\n========== GİRİŞ ==========")

    email = input("Email: ")
    password = input("Parol: ")

    user = auth_service.login(email, password)

    if not user:
        return

    if user["role"] == "admin":
        admin_panel(user)

    else:
        customer_panel(user)


# Proqramın başlanğıcı
def main():

    seed_data()

    while True:

        print("\n========== E-COMMERCE SİSTEMİ ==========")
        print("1. Qeydiyyat")
        print("2. Giriş")
        print("0. Proqramdan çixiş")

        choice = input("Seçiminiz: ")

        if choice == "1":
            register()

        elif choice == "2":
            login()

        elif choice == "0":
            print("Proqram bağlandi!")
            break

        else:
            print("Yanliş seçim!")


if __name__ == "__main__":
    main()
