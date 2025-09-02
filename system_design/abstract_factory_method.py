
#Step 0: Create Factory Interface
"""
In this step, we create the abstract factory interface NotificationFactory. 
This interface serves as a blueprint for all concrete factory classes. It defines three essential abstract methods:
create_email_notification(): Creates an email notification object.
create_sms_notification(): Creates an SMS notification object.
create_push_notification(): Creates a push notification object.
"""

from abc import ABC,abstractmethod

class NotificationFactory(ABC):
    """Abstract Factory Interface"""
    @abstractmethod
    def create_email_notification(self):
        pass
    @abstractmethod
    def create_sms_notification(self):
        pass
    @abstractmethod
    def create_push_notification(self):
        pass

# Step 1: Define Concrete Factory Classes
"""
We define the factory classes responsible for creating different types of notification objects.
 In our example, we have two concrete factories: FastNotifFactory and SendBlueFactory. Each factory is responsible for creating a family of related notification objects for a specific provider.
"""
class FastNotifFactory(NotificationFactory):
    """Concrete Factory for FastNotif"""
    def create_email_notification(self):
        return FastNotifEmailNotification()
    def create_sms_notification(self):
        return FastNotifSMSNotification()
    def create_push_notification(self):
        return FastNotifPushNotification()

class SendBlueFactory(NotificationFactory):
    """Concrete Factory for SendBlue"""
    def create_email_notification(self):
        return SendBlueEmailNotification()
    def create_sms_notification(self):
        return SendBlueSMSNotification()
    def create_push_notification(self):
        return SendBluePushNotification()
    
#Step 2: Define Abstract Product Classes
""" Next, we define the abstract product classes, which serve as interfaces for different types of notification objects.
 These abstract classes declare the methods that concrete product classes must implement.
   In our example, we have three abstract product classes: AbstractEmailNotification, AbstractSMSNotification, and AbstractPushNotification."""

class AbstractEmailNotification(ABC):
    """Abstract Product for Email Notifications"""

    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def format_content(self):
        pass
class AbstractSMSNotification(ABC):
    """Abstract Product for SMS Notifications"""

    @abstractmethod
    def send(self):
        pass

    @abstractmethod
    def encode_message(self):
        pass

class AbstractPushNotification(ABC):
    """Abstract Product for Push Notifications"""

    @abstractmethod
    def send(self):
        pass

    @abstractmethod
    def format_payload(self):
        pass

# Step 3: Define Concrete Product Classes
"""
Following that, we define concrete product classes that implement the methods declared in the abstract product classes. 
These classes represent the actual notification objects. In our example, we have concrete product classes for both FastNotif and SendBlue 
providers, covering email, SMS, and push notifications.
"""
class FastNotifEmailNotific(AbstractEmailNotification):
    """Concrete Product for Email Notifications via FastNotif"""
    def send(self):
        print("Sending email via fastnotif")
    def format_content(self):
        print("Formatting Email Content")

class FastNotifSMSNotification(AbstractSMSNotification):
    """Concrete Product for SMS Notifications via FastNotif"""

    def send(self):
        print("Sending SMS via FastNotif")

    def encode_message(self):
        print("Encoding SMS message")

class FastNotifPushNotification(AbstractPushNotification):
    """Concrete Product for Push Notifications via FastNotif"""

    def send(self):
        print("Sending Push Notification via FastNotif")

    def format_payload(self):
        print("Formatting Push Notification payload")

#Concrete product classes that SendBlueFactory creates:
class SendBlueEmailNotification(AbstractEmailNotification):
    """Concrete Product for Email Notifications via SendBlue"""

    def send(self):
        print("Sending Email via SendBlue")

    def format_content(self):
        print("Formatting Email content")

class SendBlueSMSNotification(AbstractSMSNotification):
    """Concrete Product for SMS Notifications via SendBlue"""

    def send(self):
        print("Sending SMS via SendBlue")

    def encode_message(self):
        print("Encoding SMS message")

class SendBluePushNotification(AbstractPushNotification):
    """Concrete Product for Push Notifications via SendBlue"""

    def send(self):
        print("Sending Push Notification via SendBlue")

    def format_payload(self):
        print("Formatting Push Notification payload")

#Step 4: Create Factory Mapping Dictionary

#dictionary to ,ap provider names to the factory clasess

factory_mapping = {
    "FastNotif":FastNotifFactory(),
    "SendBlue":SendBlueFactory(),
}

# Step 5-->Select Notification factory

"""
In the select_notification_factory function, we take the provider as input and use it to look up the corresponding factory object from the factory_mapping dictionary.
 If the provided provider name is not in the dictionary, we raise a ValueError to indicate an invalid provider.
"""
def select_notification_factory(provider):
    """Select and return the Notification Factory based on the provider"""
    factory = factory_mapping.get(provider)
    if factory is None:
        raise ValueError("Invalid provider")
    return factory

def send_notification(factory):
    """Create and send notifications using the selected factory"""
    email_notification = factory.create_email_notification()
    sms_notification = factory.create_sms_notification()
    push_notification = factory.create_push_notification()

    email_notification.send()
    sms_notification.send()
    push_notification.send()

#Step 6: Example Usage
"""
In the example usage section, we take user input to select a provider and then use the select_notification_factory function to get the appropriate factory object.
 We subsequently call the send_notification function to create and send notifications using the selected factory.
"""
if __name__ == "__main__":
    provider = input("Enter rhe provicer(FastNotif or SendBlue): ")
    notification_factory = select_notification_factory(provider)
    send_notification(notification_factory)