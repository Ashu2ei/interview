#Step 1: Defining the Product
"""
We start by defining the Product, which is the abstract class representing translations. 
Each translation will have a common interface with a method called localize.
"""
from abc import ABC,abstractmethod
#deifining the product
class Localizer(ABC):
    """Abstract Product: Represents translations for specific languages."""
    @abstractmethod
    def localize(self):
        """Translate the given message."""
        pass

#Step 2: Creating Concrete Products
"""
Next, we create Concrete Products, which are the translations for specific languages.
 We’ll create three concrete translation classes, one for each language: French, English, and Spanish.
"""
# Step 2: Creating Concrete Products
class FrenchLocalizer(Localizer):
    """Concrete Product: Represents translations for French."""
    def __init__(self):
        self.translation = {
            "car":"voiture",
            "bike":"bicyclette",
            "cycle":"cyclette"
        }
    def localize(self,msg):
        """Translate the message to French."""
        return self.translation.get(msg,msg)
    

class SpanishLocalizer(Localizer):
    """Concrete Product: Represents translations for Spanish."""
    def __init__(self):
        self.translations = {
          "car": "coche",
          "bike": "bicicleta",
          "cycle": "ciclo"
        }

    def localize(self, msg):
        """Translate the message to Spanish."""
        return self.translations.get(msg, msg)

class EnglishLocalizer(Localizer):
    """Concrete Product: Represents translations for English."""
    def localize(self, msg):
        """Return the message as is (no translation)."""
        return msg
    
#Step 3: Defining the Creator
"""
Now, we define the Creator, an abstract class that declares the Factory Method. The Factory Method in this case is create_localizer. 
This method will be implemented by concrete creators to create localizers for specific languages.
"""
# step 3 Defining the creator
class LocalizerFactory(ABC):
    """Abstract Creator: Defines the Factory Method to create localizers."""
    @abstractmethod
    def create_localizer(self):
        """Factory Method: Create a Localizer instance."""
        pass

#Step 4: Implementing Concrete Creators
# Step 4: Implementing Concrete Creators

class FrenchLocalizerFactory(LocalizerFactory):
    def create_localizer(self):
        return FrenchLocalizer()


def create_localizer(language="English"):
    """
    Factory Method: Create a localizer for the specified language.

    Args:
        language (str): The language for which to create a localizer.

    Returns:
        Localizer: An instance of the localizer for the specified language.
    """
    localizers = {
        "French": FrenchLocalizer,
        "English": EnglishLocalizer,
        "Spanish": SpanishLocalizer,
    }
    return localizers[language]()

########################################################################################################################################################

# if __name__ == "__main__":
#     # Create Factory instances for different languages
#     f = FrenchLocalizerFactory()

#     message = ["car", "bike", "cycle"]

#     for msg in message:
#         # Create and use localizers without knowing the concrete classes
#         print(f.create_localizer().localize(msg))
#################


if __name__ == "__main__":
    # Create localizers for different languages
    french_localizer = create_localizer("French")
    english_localizer = create_localizer("English")
    spanish_localizer = create_localizer("Spanish")

    message = ["car", "bike", "cycle"]

    for msg in message:
        # Print localized messages for each language
        print(french_localizer.localize(msg))
        # print(english_localizer.localize(msg))
        # print(spanish_localizer.localize(msg))

# https://medium.com/@amirm.lavasani/design-patterns-in-python-factory-method-1882d9a06cb4