from memento import TM
class His: 
    def __init__(self):
        self.__undo=[]
        self.__redo=[]
    def save(self,tm:TM):
        self.__undo.append(tm)
        self.__redo.clear()
    def get(self):
        for i in range(len(self.__undo)):
            print(f"{i}={self.__undo[i].saved_ss()}")
    def undo(self)->TM|None:
        if len(self.__undo)>0:
            a=self.__undo.pop()
            self.__redo.append(a)
            if len(self.__undo)==0:
                return TM("")
            return self.__undo[-1]
        else:
            return None
    def redo(self)->TM|None:
        if len(self.__redo)>0:
            a=self.__redo.pop()
            self.__undo.append(a)
            return a
        else:
            return None
            