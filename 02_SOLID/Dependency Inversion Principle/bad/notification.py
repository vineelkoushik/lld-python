from email import EmailService
from sms import SmsService
class Noti:
    def __init__(self):
        # Directly creating concrete service objects
        self.email=EmailService()
        self.sms=SmsService ()
    def notifybyemail(self,msg):
        self.email.send_email(msg)
    def notifybysms(self,msg):
        self.sms.send_sms(msg)
ns=Noti()
ns.notifybyemail("Shinchan")
ns.notifybysms("Aichan")