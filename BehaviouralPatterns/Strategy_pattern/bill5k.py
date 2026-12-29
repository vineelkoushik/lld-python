# Concrete Strategy — 10% discount for a 5k bill
from strategy import St
class Bill5k(St):
    def disc(self):
        print("discount for 5k bill is 10%")