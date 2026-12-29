class TextMemento:
    def __init__(self,text):
        self.__savedtext=text
    
    def get_saved_text(self):
        return self.__savedtext
        