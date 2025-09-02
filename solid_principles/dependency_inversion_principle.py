#Definition: High-level modules should not depend on low-level modules. Both should depend on abstractions
from abc import ABC, abstractmethod
class MessageService(ABC):
    @abstractmethod
    def send_meeage(self, message):
        pass

class EmailService(MessageService):
    def send_meeage(self, message):
        print(f"Sending Email {message}")

class Notification:
    def __init__(self, message_service: MessageService):
        self.message_service = message_service

    def notify(self, message):
        self.message_service.send_meeage(message)

# email_obj = EmailService()
# noti = Notification(email_obj)
# print(noti.notify("Hello"))


class SendMessage(ABC):
    @abstractmethod
    def send_message(self, message):
        pass

class EmailMessage(SendMessage): #low - level module
    def send_message(self, message):
        print(f"Sending the email and the message is {message}")

class Notification: #high level module
    def __init__(self, se_message:SendMessage):
        self.message_obj = se_message
    
    def notify(self, message):
        self.message_obj.send_message(message)

email_msg = EmailMessage()

notif = Notification(email_msg)
print(notif.notify("Hello"))















