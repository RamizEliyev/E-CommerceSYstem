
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
