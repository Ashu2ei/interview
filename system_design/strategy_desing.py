from abc import ABC, abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self):
        pass

class CashPayment(Payment):
    def pay(self, amount):
        print(f"Paying the cash amount of {amount}")
    
class PaymentContext:
    def __init__(self, payment_strategy):
        self.payment_strategy = payment_strategy

    def payment(self, amount):
        return self.payment_strategy.pay(amount)
    
cash_pay= CashPayment()
pay_context = PaymentContext(cash_pay)
print(pay_context.payment(100))