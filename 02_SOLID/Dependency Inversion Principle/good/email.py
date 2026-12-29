from noti import NotificationChannel
class Email(NotificationChannel):
    def send(self,msg):
        print(f"Sending Email :{msg}")