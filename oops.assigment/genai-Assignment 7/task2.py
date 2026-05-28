#task 2

class product:

        def __init__(self,name,price ,category):
                self.name = name
                self.__price = price
                self.category=category
                
        def get_price(self):
                        
                        return self.__price
                
        def set_price(self,amount):
                        if amount<0:
                                raise ValueError("amount can not be neetive")
                        self.__price = amount
                        return (self.__price)
                

    
milk = product("milk",90,"food")
sofa = product("sofa",3000,"furniture")
   

print(milk.get_price())
print(milk.set_price(400))


