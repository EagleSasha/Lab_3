import xml.etree.ElementTree as ET
from .data_provider import DataProvider
from models.vector import Vector

class XMLProvider(DataProvider):
    def serialize(self, data, filename):
        root = ET.Element("Vectors")
        for v in data:
            vec_elem = ET.SubElement(root, "Vector")
            for key, value in v.__dict__.items():
                ET.SubElement(vec_elem, key).text = str(value)
        tree = ET.ElementTree(root)
        tree.write(filename, encoding="utf-8", xml_declaration=True)

    def deserialize(self, filename):
        tree = ET.parse(filename)
        root = tree.getroot()
        vectors = []
        for elem in root.findall("Vector"):
            color = elem.find("color").text
            length = float(elem.find("length").text)
            angle = float(elem.find("angle").text)
            vectors.append(Vector(color, length, angle))
        return vectors
