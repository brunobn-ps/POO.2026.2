class Frete:
    def __init__(self, d: float, p: float):
        if d <= 0 or p <= 0:
            raise ValueError("Distância e peso devem ser maiores que zero.")
        self.__distancia = float(d)
        self.__peso = float(p)

    def get_distancia(self) -> float:
        return self.__distancia

    def get_peso(self) -> float:
        return self.__peso

    def valor_frete(self) -> float:
        return 0.01 * self.__peso * self.__distancia

    def __str__(self) -> str:
        return f"Frete Comum [Distância: {self.__distancia} km, Peso: {self.__peso} kg, Valor: R$ {self.valor_frete():.2f}]"


class FreteExpresso(Frete):
    def __init__(self, d: float, p: float, s: float):
        super().__init__(d, p)
        if s < 0:
            raise ValueError("O valor do seguro não pode ser negativo.")
        self.__seguro = float(s)

    def valor_frete(self) -> float:
        return (2 * super().valor_frete()) + (0.01 * self.__seguro)

    def __str__(self) -> str:
        return (f"Frete Expresso [Distância: {self.get_distancia()} km, Peso: {self.get_peso()} kg, "
                f"Seguro: R$ {self.__seguro:.2f}, Valor: R$ {self.valor_frete():.2f}]")


if __name__ == "__main__":
    f1 = Frete(100, 10)
    f2 = FreteExpresso(100, 10, 500)
    print(f1)
    print(f2)