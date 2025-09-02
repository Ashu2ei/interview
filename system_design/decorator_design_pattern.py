
from abc import ABC,abstractmethod
# Try to implement the coffee machine problem in a detail way
# step 1: Component - The base game character
class Character(ABC):
    """
    The Component is the base interface that defines the core behavior that can be enhanced
    . In our example, it represents the game character with a basic attack method.
    """
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def get_damage(self):
        pass

# step 2 --> Concrete component
"""
Concrete Components are the basic game characters to which we can add special abilities. 
In this step, we create the basic character class.
"""
#Basic game character

class BasiCharacter(Character):
    def get_description(self):
        return "Basic Character"
    
    def get_damage(self):
        return 10
    
# Step 3 --> Decorator
"""
The Decorator is an abstract class that also implements the Component interface. 
It has a reference to a Component object and adds its specific behavior to the component’s core. 
In this step, we create the abstract decorator class.
"""

class CharacterDecorator(Character,ABC):
    def __init__(self,character):
        self._character = character
    @abstractmethod
    def get_description(self):
        pass
    @abstractmethod
    def get_damage(self):
        pass
# Step 4--> Concrete Decorator
"""
Concrete Decorators are classes that extend the Decorator abstract class, implementing specific behaviors.
 In this step, we create concrete decorator classes for special character abilities, such as Double Damage.
"""

class DoubleDamageDecorator(CharacterDecorator):
    def get_description(self):
        return self._character.get_description() + "with Double Damage"

    def get_damage(self):
        return self._character.get_damage() * 2
    
class FireballDecorator(CharacterDecorator):
    def get_description(self):
        return self._character.get_description() + "with FireBall"

    def get_damage(self):
        return self._character.get_damage() * 20

class InvisibilityDecorator(CharacterDecorator):
    def get_description(self):
        return self._character.get_description() + "with Invisiblity"

    def get_damage(self):
        return self._character.get_damage()

    
if __name__ == "__main__":
    character = BasiCharacter()
    # print(character.get_descrition())
    # print(character.get_damage())

    # Create diffrent decorators
    double_damage_decorator = DoubleDamageDecorator(character)
    fireball_decorator = FireballDecorator(character)
    invisibility_decorator = InvisibilityDecorator(character)

    # Apply decorstors individually
    print(double_damage_decorator.get_description())
    print(double_damage_decorator.get_damage())

    print(fireball_decorator.get_description())
    print(fireball_decorator.get_damage())

    print(invisibility_decorator.get_description())
    print(invisibility_decorator.get_damage())


# https://medium.com/@fhuseynov803/the-decorator-design-pattern-with-python-791e15bf44ca

# https://medium.com/@amirm.lavasani/design-patterns-in-python-decorator-c882c0db6501