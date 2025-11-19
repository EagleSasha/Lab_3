from .data_provider import DataProvider
from models.vector import Vector

class CustomProvider(DataProvider):
    def serialize(self, data, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            for v in data:
                f.write(f"{v.color},{v.length},{v.angle}\n")

    def deserialize(self, filename):
        vectors = []
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                color, length, angle = line.strip().split(',')
                vectors.append(Vector(color, float(length), float(angle)))
        return vectors
