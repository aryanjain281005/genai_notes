#task 5
from abc import ABC, abstractmethod
class payment(ABC):

     
    @abstractmethod
    def process_payment(self,amount):
        pass


class credit_cardpayment(payment):
    def process_payment(self, amount):
        print(f"Processing Credit Card payment of ₹{amount}...")
        print(f"Credit Card payment of ₹{amount} successful!\n")


class upi_payment(payment):
    def process_payment(self, amount):
        print(f" Processing UPI payment of ₹{amount}...")
        print(f" UPI payment of ₹{amount} successful!\n")



credit = credit_cardpayment()
print(credit.process_payment(1800))
upi = upi_payment()
print(upi.process_payment(1499))

