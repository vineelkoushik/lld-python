from notiservice import NotiService
from sms import Sms
from email import Email

sms=Sms()
email=Email()
ns=NotiService(sms)
ns.notify("Shiro...")