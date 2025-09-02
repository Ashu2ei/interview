

# Step 1 --> Subject(Manage a list of Observers and notifies them of changes)

from abc import ABC,abstractmethod

class Subject(ABC): #we can make this class and abstract
    def __init__(self):
        self._observer = set()
        print(type(self._observer))
    
    def attach(self,observer):
        """
        Adds and observer to the subject list
        """
        self._observer.add(observer)

    def detach(self,observer):
        """
        Removes an observer from the subject's list
        """
        self._observer.remove(observer)
    
    def notify_observer(self):
        """
        Notify all attached observers
        """
        for observer in self._observer:
            observer.update()

# Step 2 --> Observer Interface()
# Declares a method for receiving updates, ensuring conformity among observers.

class Observer(ABC):
    @abstractmethod
    def update(self):
        """
        Abstract method for recieving updated
        """
        pass

# Step3--> Concrete Observer
# Implements the update method to process received updates.

class ConcreteObserver(Observer):
    def __init__(self,name):
        self.name = name
    
    def update(self):
        """
        Recieve Notification and prints it
        """
        print(f"{self.name} has been notified")

# step 4 --> Client
# Creates a subject,and observers,attaches observers to the subject , and notifies observers with a message
if __name__ == "__main__":

    # create a subject

    subject = Subject()
    
    # Create Observers
    observer1 = ConcreteObserver("Observer1")
    observer2 = ConcreteObserver("Observer2")
    observer3 = ConcreteObserver("Observer3")

    # Attach observers to the subject
    subject.attach(observer1)
    subject.attach(observer2)
    subject.attach(observer3)

    # Notify observers
    subject.notify_observer()