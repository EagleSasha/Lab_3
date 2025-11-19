from abc import ABC, abstractmethod

class DataProvider(ABC):
    @abstractmethod
    def serialize(self, data, filename):
        pass

    @abstractmethod
    def deserialize(self, filename):
        pass
