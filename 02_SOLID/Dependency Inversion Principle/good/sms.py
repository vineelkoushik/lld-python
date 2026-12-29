from noti import NotificationChannel
class Sms(NotificationChannel):
    def send(self,msg):
        print(f"Sending SMS :{msg}")