
class Conta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def transferir(self, destino, valor):
        if not isinstance(destino, Conta):
            raise TypeError("Destinatário precisa possuir uma conta ou ser uma conta")

        if not isinstance(valor, (int, float)) or isinstance(valor, bool):
            raise TypeError("Valor precisa ser do tipo NUMÉRICO")

        if valor <= 0:
            raise ValueError("Valor não pode ser menor ou igual a 0")

        if valor > self.saldo:
            raise ValueError("Valor não pode ser maior que saldo atual")

        self.saldo -= valor
        destino.saldo += valor


ana = Conta("Ana", 100)
bruno = Conta("Bruno", 50)

ana.transferir(bruno, 30)
ana.transferir(bruno, 150)

print(ana.saldo)
print(bruno.saldo)
