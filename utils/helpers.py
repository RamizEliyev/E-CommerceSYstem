
def generate_id(items):

    if not items:
        return 1

    ids = [int(item["id"]) for item in items]

    return max(ids) + 1


def show_message(message):

    print("\n" + "=" * 40)
    print(message)
    print("=" * 40)


def show_products(products):

    if not products:
        print("Məhsul tapilmadi!")
        return

    for product in products:

        print("-" * 30)
        print("ID:", product["id"])
        print("Ad:", product["name"])
        print("Qiymət:", product["price"])
        print("Anbar sayi:", product["stock"])
        print("Təsvir:", product.get("description", "Təsvir yoxdur"))



def show_header(title):
    print("\n")
    print("\033[96m" + "=" * 50 + "\033[0m")
    print("\033[1;97m" + title.center(50) + "\033[0m")
    print("\033[96m" + "=" * 50 + "\033[0m")


def show_menu(items):
    print()
    for item in items:
        print("\033[93m" + item + "\033[0m")
    print("\033[96m" + "-" * 50 + "\033[0m")


def show_success(message):
    print("\033[92m[ UĞURLU ] " + message + "\033[0m")


def show_error(message):
    print("\033[91m[ XƏTA ] " + message + "\033[0m")
