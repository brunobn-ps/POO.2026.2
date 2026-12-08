from abc import ABC, abstractmethod
import math

class Figura3D(ABC):
    @abstractmethod
    def get_volume(self) -> float:
        pass


class Esfera(Figura3D):
    def __init__(self, raio: float):
        if raio <= 0:
            raise ValueError("O raio deve ser positivo.")
        self.__raio = float(raio)

    def get_volume(self) -> float:
        return (4 / 3) * math.pi * (self.__raio ** 3)

    def __str__(self) -> str:
        return f"Esfera(raio={self.__raio}, volume={self.get_volume():.2f})"


class Cubo(Figura3D):
    def __init__(self, lado: float):
        if lado <= 0:
            raise ValueError("O lado deve ser positivo.")
        self.__lado = float(lado)

    def get_volume(self) -> float:
        return self.__lado ** 3

    def __str__(self) -> str:
        return f"Cubo(lado={self.__lado}, volume={self.get_volume():.2f})"


if __name__ == "__main__":
    figuras: list[Figura3D] = [Esfera(3), Cubo(4)]
    for fig in figuras:
        print(fig)