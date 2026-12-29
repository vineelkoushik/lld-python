from noti import NotificationChannel
class NotiService:
    def __init__(self,channel:NotificationChannel):
        self.channel=channel
    def notify(self,msg):
        self.channel.send(msg)