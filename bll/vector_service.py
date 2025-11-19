from models.vector import Vector
from dal.entity_context import EntityContext

class VectorService:
    def __init__(self, provider_type: str):
        self.context = EntityContext(provider_type)
        self.vectors = []

    def add_vector(self, color, length, angle):
        self.vectors.append(Vector(color, length, angle))

    def increase_all(self, times):
        for v in self.vectors:
            v.increase(times)

    def decrease_all(self, times):
        for v in self.vectors:
            v.decrease(times)

    def get_all(self):
        return [v.info() for v in self.vectors]

    def save(self, filename):
        self.context.save(self.vectors, filename)

    def load(self, filename):
        self.vectors = self.context.load(filename)
