# Concrete Strategy — 15% discount for a 10k bill
from strategy import St
class Bill10k(St):
    def disc(self):
        print("discount for 10k bill is 15%")