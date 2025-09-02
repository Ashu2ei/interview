class Person:

    def __init__(self, first, last):
        print("Entering parent class")
        self.first = first
        self.last = last

    def name(self):
        return f"{self.first} {self.last}"


class Employee(Person):
    def __init__(self, first, last, emp_id):
        super().__init__(first, last)
        self.emp_id = emp_id


    def detail(self):
        return f"Employee name is {self.first} {self.last} and employee id is {self.emp_id}"
    
# obj = Employee('Ashutosh','Mishra',7532)
# print(obj.detail())

###################################################### Overriding attributes and Methods ##################

class Rectangle:
    sides = 4
    all_sides_equal = False
    opposite_sides_equal = True
    type = 'rectangle'

    def area(self):
        length = int(input("Enter the length:"))
        width = int(input("Enter the width:"))

        return length*width

class Square(Rectangle):
    all_sides_equal = True
    type = 'square'

    def area(self):
        side = int(input("Enter the side:"))
        return side**2
# obj = Square()
# print(obj.area())
###############################################################


class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species
    def speak(self):
        return 'blah blah'

class Cat(Animal):

    def __init__(self, name, species, color):
        super().__init__(name, species)
        self.color = color

    def speak(self):
        return f'{self.name} does Meow Meow'
cat_obj = Cat("laila", "desi", "black")
print(cat_obj.speak())