#task 3


class product:
    def __init__(self,name,price ,category):
        self.name = name
        self.price = price
        self.category=category

    def get_info(self):
        return(f"name ={self.name},\nprice={self.price},\ncategory={self.category}")    

    

class electronic_product(product):

    def __init__(self, name, price, category,warranty_years):
        super().__init__(name,price ,category)
        self.warranty_years = warranty_years

    def get_info(self):
        return(f"name ={self.name},\nprice={self.price},\ncategory={self.category},\nwarranty_years = {self.warranty_years}")        
        
    
milk = product("milk",90,"food")
mobile  = electronic_product("vivo",12000,"electronic",2)

print(milk.get_info())

print(mobile.get_info())