from abc import ABC,abstractmethod

class Character(ABC):
    @abstractmethod
    def get_description(self):
        pass

    @abstractmethod
    def get_damage(self):
        pass

class BasicCharacter(Character):
    def get_description(self):
        return "Basic Character"
    def get_damage(self):
        return 10
    
class CharacterDecorator(Character,ABC):
    @abstractmethod
    def get_description(self):
        pass
    @abstractmethod
    def get_damage(self):
        pass

class DoubleDamageDecorator(CharacterDecorator):
    def __init__(self,character):
        self._character = character
    def get_description(self):
        return self._character.get_description() + " Double Damage"
    def get_damage(self):
        return 10*2
    

if __name__ == "__main__":
    character = BasicCharacter()
    print(character.get_description())
    print(character.get_damage())
    #double damage
    double_damage_decorator = DoubleDamageDecorator(character)
    print(double_damage_decorator.get_description())
    print(double_damage_decorator.get_damage()) 