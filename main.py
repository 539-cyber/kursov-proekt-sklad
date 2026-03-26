from models import Product

products = []

def add_product():
    name = input("Име на продукта: ")
    category = input("Категория: ")
    price = float(input("Цена: "))
    quantity = int(input("Количество: "))
    
    product = Product(name, category, price, quantity)
    products.append(product)
    print("Продуктът е добавен успешно!\n")


def show_products():
    if not products:
        print("Няма налични продукти.\n")
        return
    
    for product in products:
        product.show_info()
    print()


def find_product():
    search_name = input("Въведи име за търсене: ")
    
    for product in products:
        if product.name.lower() == search_name.lower():
            product.show_info()
            return
    
    print("Продуктът не е намерен.\n")


def add_stock():
    name = input("Кой продукт искаш да заредиш: ")
    
    for product in products:
        if product.name.lower() == name.lower():
            amount = int(input("Количество за добавяне: "))
            product.add_stock(amount)
            return
    
    print("Продуктът не е намерен.\n")


def remove_stock():
    name = input("Кой продукт искаш да намалиш: ")
    
    for product in products:
        if product.name.lower() == name.lower():
            amount = int(input("Количество за премахване: "))
            product.remove_stock(amount)
            return
    
    print("Продуктът не е намерен.\n")


def sort_by_price():
    sorted_products = sorted(products, key=lambda x: x.price)
    
    print("Сортирани продукти по цена:")
    for product in sorted_products:
        product.show_info()
    print()


def low_stock():
    print("Продукти с ниска наличност (под 5):")
    for product in products:
        if product.quantity < 5:
            product.show_info()
    print()


def menu():
    while True:
        print("===== Складова система =====")
        print("1. Добави продукт")
        print("2. Покажи всички продукти")
        print("3. Търси продукт")
        print("4. Добави количество")
        print("5. Премахни количество")
        print("6. Сортирай по цена")
        print("7. Ниска наличност")
        print("0. Изход")

        choice = input("Избери опция: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            show_products()
        elif choice == "3":
            find_product()
        elif choice == "4":
            add_stock()
        elif choice == "5":
            remove_stock()
        elif choice == "6":
            sort_by_price()
        elif choice == "7":
            low_stock()
        elif choice == "0":
            print("Изход от програмата.")
            break
        else:
            print("Невалиден избор!\n")


if __name__ == "__main__":
    menu()