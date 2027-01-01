from typing import List
from abc import ABC,abstractmethod
class Song:
    def __init__(self,title):
        self.__title=title
    def get_title(self):
        return self.__title
class Iterator(ABC):
    @abstractmethod
    def has_next(self):
        pass
    @abstractmethod
    def next(self):
        pass
# let in future we arfe using linkedlist too
# class LinkedListIterator(Iterator):
# even this will contain have has_next() and next()
# pass

class ListIterator(Iterator):
    def __init__(self,song_list:List[Song]):
        self.__song_list=song_list
        self.__pos=0
    def has_next(self):
        if self.__pos<len(self.__song_list):
            return True
        return False
    def next(self)->Song|None:
        while self.has_next()==True:
            song=self.__song_list[self.__pos]
            self.__pos+=1
            return song
        return None
class PlayList:
    def __init__(self):
        self.__playlist:List[Song]=[]
    def add_song(self,song:Song):
        self.__playlist .append(song)
    def iterator(self)->ListIterator:
        return ListIterator(self.__playlist)
pl=PlayList()
pl.add_song(Song("song1"))
pl.add_song(Song("song2"))
pl.add_song(Song("song3"))
it=pl.iterator()
while it.has_next():
    print(it.next().get_title())
