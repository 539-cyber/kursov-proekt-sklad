class Product:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def add_stock(self, amount):
        if amount > 0:
            self.quantity += amount
            print(f"Добавени {amount} броя към {self.name}.")
        else:
            print("Невалидно количество!")

    def remove_stock(self, amount):
        if amount > self.quantity:
            print("Недостатъчна наличност!")
        elif amount > 0:
            self.quantity -= amount
            print(f"Премахнати {amount} броя от {self.name}.")
        else:
            print("Невалидно количество!")

    def is_available(self):
        return self.quantity > 0

    def show_info(self):
        print(f"Име: {self.name} | Категория: {self.category} | Цена: {self.price} | Количество: {self.quantity}")