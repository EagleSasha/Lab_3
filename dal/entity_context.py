from .json_provider import JSONProvider
from .xml_provider import XMLProvider
from .binary_provider import BinaryProvider
from .custom_provider import CustomProvider

class EntityContext:
    def __init__(self, provider_type: str):
        self.provider = self._get_provider(provider_type)

    def _get_provider(self, provider_type: str):
        providers = {
            "json": JSONProvider(),
            "xml": XMLProvider(),
            "binary": BinaryProvider(),
            "custom": CustomProvider()
        }
        return providers.get(provider_type.lower(), JSONProvider())

    def save(self, data, filename):
        self.provider.serialize(data, filename)

    def load(self, filename):
        return self.provider.deserialize(filename)
