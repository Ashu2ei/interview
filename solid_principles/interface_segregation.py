#Definition: Clients should not be forced to depend on interfaces they do not use.
#Imagine an interface for a device with multiple functionalities:

# class MultifunctionDevice:
#     def print(self, document):
#         pass

#     def scan(self, document):
#         pass

#     def fax(self, document):
#         pass
# this desing is not a good one because what if someone want the use only scan or fax or print

# refactored code

from abc import ABC, abstractmethod

class Scanner(ABC):
    @abstractmethod
    def scan(self, document):
        pass

class Fax(ABC):
    @abstractmethod
    def fax(self, document):
        pass
class Printer(ABC):
    @abstractmethod
    def printer(self, document):
        pass

class SimplePrinter(Printer):
    def printer(self, document):
        print(f"Printing the {document}")

# sim = SimplePrinter()
# print(sim.printer("hello"))

class MultipleOperation(Scanner, Fax, Printer):
    def scan(self, document):
        print(f"Scan the {document}")
    
    def fax(self, document):
        print(f"Fax the {document}")

    def printer(self, document):
        print(f"Printing the {document}")

all_obj = MultipleOperation()
print(all_obj.printer("Hello"))
print(all_obj.scan("Hello"))
print(all_obj.fax("Hello"))