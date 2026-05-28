#task 1


class product:
    def __init__(self,name,price ,category):
        self.name = name
        self.price = price
        self.category=category

    def get_info(self):
        print(f"name ={self.name},price={self.price},category={self.category}")    

    def get_discount(self,percent):
        return self.price - self.price * (percent / 100)

    
milk = product("milk",90,"food")
sofa = product("sofa",3000,"furniture")




milk.get_info()
print(milk.get_discount(50))
sofa.get_info()
print(sofa.get_discount(20))