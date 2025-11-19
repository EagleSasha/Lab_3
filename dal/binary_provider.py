import pickle
from .data_provider import DataProvider

class BinaryProvider(DataProvider):
    def serialize(self, data, filename):
        with open(filename, 'wb') as f:
            pickle.dump(data, f)

    def deserialize(self, filename):
        with open(filename, 'rb') as f:
            return pickle.load(f)
