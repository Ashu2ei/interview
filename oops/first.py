#static method
class MathUtils:
    @staticmethod
    def add(x, y):
        return x + y
    @staticmethod
    def subtract(x, y):
        return x - y
    
# adding multiple utility function together in  a class ,so that we can directly call the method with class name ,no need to create object
# This approach helps to keep the namespace clean and organized,
# grouping multiple utility function together
# obj = MathUtils()
# print(obj.add(1,2))
#print(MathUtils.add(1,2))

########################################################
# class method
#A class method is one that belongs to the class as a whole. It doesn't require an instance. Instead, 
# the class will automatically be sent as the first argument
class MyClass:
    count = 0

    def __init__(self, data):
        self.data = data
        MyClass.count += 1
    
    @classmethod
    def get_count(cls,data):
        return data # This method simply returns the data argument as-is.
        return cls(data) # This method uses the class (cls) to create a new instance of the class using data.
#print(MyClass.get_count(10))
# obj = MyClass.get_count(10)
# print(obj.data)
#Class methods can serve as alternative ways to create instances of a class.
#  This is particularly useful when you need to create objects from different input formats or with specific initializations not handled by the default __init__ method.


# Modifying Class State: Class methods can be used to modify class-level attributes, which affect all instances of the class.
#  This is useful for maintaining shared state or configurations across all objects of a particular type.
class Detail:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    
    @classmethod
    def show(cls, name , year):
        return cls(name , year)

obj = Detail.show('Ashu',1995)
print(obj)