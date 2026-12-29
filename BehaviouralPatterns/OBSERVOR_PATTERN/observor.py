from abc import ABC,abstractmethod
class Ob(ABC):
    @abstractmethod
    def update(self,temp):
        pass