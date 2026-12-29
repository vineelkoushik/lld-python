from textmemento import TextMemento
from typing import List
class His:
    def __init__(self):
        self.__history:List=[]
        self.__redo_history = []
    def save_state(self,tm:TextMemento):
        self.__history.append(tm)
        self.__redo_history.clear()
    def get_his(self):
        for i in range(len(self.__history)):
            print(f"{i} = {self.__history[i].get_saved_text()}")
    def undo(self)->TextMemento | None:
        if len(self.__history)>0:
            a=self.__history.pop()
            self.__redo_history.append(a)
            if len(self.__history)==0:
                return TextMemento("")
            return self.__history[-1]
        else:
            return None
    def redo(self)->TextMemento | None:
        if len(self.__redo_history)>0:
            a=self.__redo_history.pop()
            self.__history.append(a)
            return a
        else:
            return None
            