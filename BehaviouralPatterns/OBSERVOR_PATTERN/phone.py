# Concrete Observer (depends on the Subject and reacts to its notifications)
from observor import Ob
class Phone(Ob):
    def update(self,temp):
        print(f"Phone is updated with temperature {temp}")