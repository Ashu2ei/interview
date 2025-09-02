from abc import ABC,abstractmethod

# 0 --> create abstract notification factory
class NotificationFactory(ABC):

    @abstractmethod
    def create_email_notification(self):
        pass
    @abstractmethod
    def create_sms_notification(self):
        pass
    @abstractmethod
    def create_push_notification(self):
        pass

# 1--> Create concreate class of Notification factory

class FastNotifFactory(NotificationFactory):

    def create_email_notification(self):
        return FastNotifEmailNotification()
    def create_sms_notification(self):
        return FastNotifSmsNotification()
    def create_push_notification(self):
        return FastNotifPushNotification()

# 2 --> Creating abstract product class

class AbstractEmailNotif(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def format_payload(self):
        pass
class AbstractSmsNotif(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def encode_message(self):
        pass
class AbstractPushNotif(ABC):
    @abstractmethod
    def send(self):
        pass
    @abstractmethod
    def format_message(self):
        pass
# 3 --> Concrete product class

class FastNotifEmailNotification(AbstractEmailNotif):
    def send(self):
        print("Sending the Email:")
    def format_payload(self):
        print("Formatting the payload:")

class FastNotifSmsNotification(AbstractSmsNotif):
    def send(self):
        print("Sending the Sms")
    def encode_message(self):
        print("Encoding the message")
class FastNotifPushNotification(AbstractPushNotif):
    def send(self):
        print("Sending the Push message")
    def format_message(self):
        print("Formatting the message")

factory = FastNotifFactory()

def select_factory(factory):
    if not factory:
        raise ValueError("Invalid factory")
    return factory

def send_notification(factory):
    email_notification = factory.create_email_notification()
    sms_notification = factory.create_sms_notification()
    push_notification = factory.create_push_notification()

    email_notification.send()
    sms_notification.send()
    push_notification.send()

if __name__ == "__main__":
    factory = select_factory(factory)
    send_notification(factory)