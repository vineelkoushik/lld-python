# Concrete Observer (depends on the Subject and reacts to its notifications)
from observor import Ob
class Calculator(Ob):
    def update(self,temp):
        print(f"Calculator is updated with temperature {temp}")
