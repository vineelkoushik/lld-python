from abc import ABC, abstractmethod
# Abstract Class
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        pass
# Concrete Class 1
class EmailNotification(Notification):
    def send(self, message):
        print(f"Sending Email: {message}")
# Concrete Class 2
class SMSNotification(Notification):
    def send(self, message):
        print(f"Sending SMS: {message}")
# Common function
def notify(service: Notification, message):
    service.send(message)
email = EmailNotification()
sms = SMSNotification()
notify(email, "Your order has been confirmed!")
notify(sms, "Your payment was successful!")