#task 4
class product:
    def __init__(self,name,price ,category):
        self.name = name
        self.price = price
        self.category=category

    def get_info(self):
        return(f"product category \n \n name ={self.name},\nprice={self.price},\ncategory={self.category}")    

class laptop(product):
    def __init__(self,name,price ,category,operating_system):
        super().__init__(name,price ,category)
        self.operating_system = operating_system

    def get_info(self):
        return (f"laptop categogy \n \n name ={self.name},\nprice={self.price},\ncategory={self.category},\n operating_system = {self.operating_system}")
    
class mobile(product):
    def __init__(self,name,price ,category,ram):
        super().__init__(name,price ,category)
        self.ram = ram

    def get_info(self):
        return (f"mobile categogy \n \n name ={self.name},\nprice={self.price},\ncategory={self.category}, \n ram = {self.ram}")
    

    
milk = product("milk",90,"food")

apple = laptop("apple",90000,"laptop","mac os")

vivo = mobile("vivo",30000,"mobile","16gb")



products = [milk, apple, vivo]


for p in products:
    print(p.get_info())
    print("-" * 20)





