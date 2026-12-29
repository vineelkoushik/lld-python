# Strategy interface — the common contract every discount strategy must follow
from abc import ABC,abstractmethod
class St(ABC):
    @abstractmethod
    def disc(self):
        pass