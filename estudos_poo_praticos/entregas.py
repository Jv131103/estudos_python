class Veiculo:
    def __init__(self, placa, capacidade_maxima) -> None:
        self.placa = placa
        self.trata_capacidade_maxima(capacidade_maxima)
        self.__capacidade_maxima = capacidade_maxima
        self.entregas_realizadas = 0

    def trata_capacidade_maxima(self, capacidade_maxima):
        if not isinstance(capacidade_maxima, (int, float)) or isinstance(capacidade_maxima, bool):
            raise TypeError("Tipo inválido para capacidade_maxima, só aceita INT / FLOAT")

        if capacidade_maxima <= 0:
            raise ValueError("Capacidade máxima não pode obter valores menores ou iguais a zero")

    @property
    def capacidade_maxima(self):
        return self.__capacidade_maxima

    def tratar_peso(self, peso):
        if not isinstance(peso, (int, float)) or isinstance(peso, bool):
            raise TypeError("Tipo inválido para peso, só aceita INT / FLOAT")

        if peso <= 0:
            raise ValueError("Peso não pode ser menor ou igual a 0")

        if peso > self.__capacidade_maxima:
            raise ValueError("Peso é maior que capacidade máxima exigida")

    def realizar_entrega(self, peso):
        self.tratar_peso(peso)
        self.entregas_realizadas += 1


class Moto(Veiculo):
    def __init__(self, placa, cilindradas) -> None:
        super().__init__(placa, 20)
        self.cilindradas = cilindradas


class Van(Veiculo):
    def __init__(self, placa, modelo) -> None:
        super().__init__(placa, 200)
        self.modelo = modelo


moto = Moto("XYZ12A4", 2000)
van = Van("WXY45E7", "Mercedez-Bens Sprinter")

moto.realizar_entrega(20)
moto.realizar_entrega(12)
try:
    moto.realizar_entrega(75)
except ValueError as ve:
    print(ve)
try:
    moto.realizar_entrega(0)
except ValueError as ve:
    print(ve)
try:
    moto.realizar_entrega(True)
except TypeError as te:
    print(te)
assert moto.entregas_realizadas == 2

van.realizar_entrega(135)
van.realizar_entrega(200)
try:
    van.realizar_entrega(210)
except ValueError as ve:
    print(ve)
try:
    van.realizar_entrega(0)
except ValueError as ve:
    print(ve)
try:
    van.realizar_entrega(True)
except TypeError as te:
    print(te)
assert van.entregas_realizadas == 2
