class Vector:
    def __init__(self, color: str, length: float, angle: float):
        self.color = color
        self.length = length
        self.angle = angle  # у градусах

    def increase(self, times: float):
        self.length *= times

    def decrease(self, times: float):
        if times != 0:
            self.length /= times

    def info(self):
        return f"Колір: {self.color}, довжина: {self.length:.2f}, кут: {self.angle}°"
