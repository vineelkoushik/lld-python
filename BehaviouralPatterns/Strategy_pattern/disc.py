# Context — holds a strategy and delegates the work to it (swap anytime)
from strategy import St
class Ds:
    def __init__(self,st:St):
        self.__st=st
    def set(self,nst:St):
        self.__st=nst
    def process(self):
        self.__st.disc()