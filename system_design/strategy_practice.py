
from abc import ABC,abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(saelf):
        pass

class CashPayment(Payment):
    def pay(self,amount):
        print(f"{amount} has been paid by Cash Method")

class CardPayment(Payment):
    def pay(self,amount):
        print(f"{amount} has been paid by Card Method")

class UPIPayment(Payment):
    def pay(self,amount):
        print(f"{amount} has been paid by UPI Method")
    
class PaymentContext:
    def __init__(self,payment_starategy):
        self.payment_strategy = payment_starategy

    def set_payment_strategy(self,payment_starategy):
        self.payment_strategy = payment_starategy

    def make_payment(self,amount):
        self.payment_strategy.pay(amount)

if __name__ == "__main__":
    cash_payment = CashPayment()
    card_Payment = CardPayment()
    upi_payment =  UPIPayment()

    payment_context = PaymentContext(cash_payment)
    payment_context.make_payment(100)

    payment_context = PaymentContext(cash_payment)
    payment_context.make_payment(100)

    payment_context = PaymentContext(upi_payment)
    payment_context.make_payment(100)