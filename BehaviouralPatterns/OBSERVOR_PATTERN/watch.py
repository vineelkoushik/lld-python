from observor import Ob
class Watch(Ob):
    def update(self,temp):
        print(f"Watch is updated with temperature {temp}")