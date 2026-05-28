#task 6


class product:
    def __init__(self,name,price ,category):
        self.name = name
        self.price = price
        self.category=category

    def __str__(self):
        return f"product: name - {self.name}, price- {self.price}, category - {self.category}"    

    def __add__(self,other):
        return self.price+other.price
    
    
milk = product("milk",90,"food")
sofa = product("sofa",3000,"furniture")

print(milk)
print(sofa)


print((milk + sofa))


''' here in this print((milk + sofa)) ---- print(__add__(milk and sofa))----print(3090)--now this does not follow the str i create as 
def __str__(self):
        return f"product: name - {self.name}, price- {self.price}, category - {self.category}"    
        
        print(3090) follow simple str as print statement because 3090 does not belogs to the class and we know it work previous as milk and sofa are from that class 
         
          that mean inside methond is object from that class then method overiding work '''


