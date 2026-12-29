from chef import Chef
from dosaorder import Dosa
from idlyorder import Idly
from waiter import Waiter
chef=Chef()
idly=Idly(chef)
dosa=Dosa(chef)
waiter=Waiter()
waiter.take_order(idly)
