import json
from .data_provider import DataProvider
from models.vector import Vector

class JSONProvider(DataProvider):
    def serialize(self, data, filename):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump([v.__dict__ for v in data], f, ensure_ascii=False, indent=4)

    def deserialize(self, filename):
        with open(filename, 'r', encoding='utf-8') as f:
            json_data = json.load(f)
            return [Vector(**v) for v in json_data]
