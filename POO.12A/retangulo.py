import math

class Retangulo:
    def __init__(self, b: float, h: float):
        if b <= 0 or h <= 0:
            raise ValueError("Base e altura devem ser valores positivos.")
        self.__b = float(b)
        self.__h = float(h)

    def get_base(self) -> float:
        return self.__b

    def get_altura(self) -> float:
        return self.__h

    def calc_area(self) -> float:
        return self.__b * self.__h

    def calc_diagonal(self) -> float:
        return math.hypot(self.__b, self.__h)

    def __str__(self) -> str:
        return f"Retângulo [Base = {self.__b}, Altura = {self.__h}, Área = {self.calc_area():.2f}, Diagonal = {self.calc_diagonal():.2f}]"


class Quadrado(Retangulo):
    def __init__(self, l: float):
        super().__init__(l, l)

    def __str__(self) -> str:
        return f"Quadrado [Lado = {self.get_base()}, Área = {self.calc_area():.2f}, Diagonal = {self.calc_diagonal():.2f}]"


if __name__ == "__main__":
    r = Retangulo(3, 4)
    q = Quadrado(5)
    print(r)
    print(q)