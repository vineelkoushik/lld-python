from memento import TM
class Org:
    def __init__(self,text):
        self.__text=""
    def write(self,nt):
        self.__text+=nt
    def get(self):
        return self.__text
    def save(self):
        return TM(self.__text)
    def restore(self,tm):
        self.__text=tm.saved_ss()