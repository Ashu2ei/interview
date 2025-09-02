

# class PriceCalculator:
#     def calculate_price(self, item, discount_type):
#         if discount_type == "percentage":
#             return item.price * (1 - item.discount_rate)
#         elif discount_type == "fixed":
#             return item.price - item.discount_amount
        

################################################################################

from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    @abstractmethod
    def calculate(self, price):
        pass

class FixedPriceStrategy(DiscountStrategy):
    def __init__(self, discount_rate):
        self.discount_rate = discount_rate

    def calculate(self, price):
        return price - self.discount_rate

class PriceCalculator:
    def caculate_price(self, price, discount_strategy):
        return discount_strategy.calculate(price)

fixed_str = FixedPriceStrategy(10)

price_obj = PriceCalculator()
print(price_obj.caculate_price(1000, fixed_str))