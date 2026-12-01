class Conta:
    def __init__(self, titular, saldo) -> None:
        self.titular = titular
        self.saldo = saldo

    def sacar(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor precisa ser do tipo NUMÉRICO")

        if valor <= 0:
            raise ValueError("Valor não pode ser menor ou igual a 0")

        if valor > self.saldo:
            raise ValueError("Valor não pode ser maior que saldo atual")

        self.saldo -= valor

    def depositar(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor precisa ser do tipo NUMÉRICO")

        if valor <= 0:
            raise ValueError("Valor não pode ser menor ou igual a 0")

        self.saldo += valor

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, valor):
        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor precisa ser do tipo NUMÉRICO")

        if valor < 0:
            raise ValueError("Valor não pode ser menor ou igual a 0")

        self.__saldo = valor


class Transferencia:
    @staticmethod
    def transferir(origem, destino, valor):
        if not isinstance(origem, Conta):
            raise TypeError("Conta de origem deve ser do tipo Conta")

        if not isinstance(destino, Conta):
            raise TypeError("Conta de destino deve ser do tipo Conta")

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor precisa ser do tipo NUMÉRICO")

        if valor <= 0:
            raise ValueError("Valor não pode ser menor ou igual a 0")

        if origem is destino:
            raise ValueError("Não é permitido fazer transferência para a mesma conta")

        origem.sacar(valor)
        try:
            destino.depositar(valor)
        except Exception as e:
            print(f"Depósito não realizado: {e}")
            origem.depositar(valor)
            raise


ana = Conta("Ana", 100)
print(ana.saldo)
ana.sacar(40)
print(ana.saldo)
ana.depositar(150)
print(ana.saldo)

bruno = Conta("Bruno", 1500)
bruno.depositar(200)

Transferencia.transferir(ana, bruno, 200)

print(ana.saldo)
print(bruno.saldo)
