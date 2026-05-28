# Product Class (needed to store product data)
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __add__(self, other):
  
        return self.price + other.price

    def display(self):
        print(f"Product: {self.name}, Price: {self.price}")



class Inventory:
    def __init__(self):
        self.products = [] 

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, name):
        self.products = [p for p in self.products if p.name != name]

    def get_total_value(self):
        total = 0
        for product in self.products:
            total += product.price
        return total

    def show_all_products(self):
        for product in self.products:
            product.display()



class Store:
    def __init__(self, store_name):
        self.store_name = store_name
        self.inventory = Inventory()

    def add_new_product(self):
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        product = Product(name, price)
        self.inventory.add_product(product)

    def show_summary(self):
        print(f"\nStore: {self.store_name}")
        print(f"Total Products: {len(self.inventory.products)}")
        print(f"Total Value: {self.inventory.get_total_value()}")



store = Store("My Store")

store.inventory.add_product(Product("Pen", 10))
store.inventory.add_product(Product("Notebook", 50))
store.inventory.add_product(Product("Bag", 500))


store.inventory.show_all_products()

store.show_summary()


p1 = store.inventory.products[0]
p2 = store.inventory.products[1]

print("\nCombined price of two products:", p1 + p2)