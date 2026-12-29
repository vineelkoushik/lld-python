from textmemento import TextMemento
class TextEd:
    def __init__(self): 
        self.__text= ""
    def write(self,newtext):
        self.__text+=newtext
    def get_text(self)->str:
        return self.__text
    def save(self)->TextMemento:
        return TextMemento(self.__text)
    def restore(self,tm:TextMemento):
        if tm is not None:
            self.__text=tm.get_saved_text()
