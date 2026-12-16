class Cliente:
    def __init__(self, nome, saldo) -> None:
        self.nome = nome
        if not isinstance(saldo, (int, float)) or isinstance(saldo, bool):
            raise TypeError("Saldo deve ser do tipo Numérico(int, float)")

        if saldo < 0:
            raise ValueError("Saldo não pode ser menor ou igual a 0")

        self.__saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    def _validar_quantidade(self, quantidade):
        if not isinstance(quantidade, int) or isinstance(quantidade, bool):
            raise TypeError("Quantidade deve ser do tipo Numérico(int)")

        if quantidade <= 0:
            raise ValueError("quantidade não pode ser menor ou igual a 0")

    def utilizar_creditos(self, quantidade):
        self._validar_quantidade(quantidade)
        if quantidade > self.__saldo:
            raise ValueError("Valor a mais do que têm no saldo")

        self.__saldo -= quantidade

    def receber_creditos(self, quantidade):
        self._validar_quantidade(quantidade)
        self.__saldo += quantidade

    def transferir(self, cliente, quantidade):
        if not isinstance(cliente, Cliente):
            raise TypeError("O parâmetro cliente precisa ser do tipo Cliente. Operação cancelada!")

        if cliente is self:
            raise ValueError("Não é permitido fazer transferência para a mesma conta")

        self.utilizar_creditos(quantidade)
        try:
            cliente.receber_creditos(quantidade)
        except Exception as e:
            print(f"Tranferência não realizada: {e}")
            self.receber_creditos(quantidade)
            raise


class ClienteComFalha(Cliente):
    def receber_creditos(self, quantidade):
        raise RuntimeError("Falha simulada")


class ClienteComFalhaDepois(Cliente):
    def receber_creditos(self, quantidade):
        super().receber_creditos(quantidade)
        raise RuntimeError("Falha depois do recebimento")


def testes1():
    ana = Cliente("Ana", 100)
    print(ana.saldo)
    ana.receber_creditos(20)
    assert ana.saldo == 120
    try:
        ana.receber_creditos(True)
    except TypeError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um TypeError")
    assert ana.saldo == 120
    try:
        ana.utilizar_creditos(0)
    except ValueError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um ValueError")
    assert ana.saldo == 120
    ana.utilizar_creditos(40)
    print(ana.saldo)
    ana.utilizar_creditos(60)
    print(ana.saldo)
    try:
        ana.utilizar_creditos(-5)
        print(ana.saldo)
    except ValueError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um ValueError")
    try:
        ana.utilizar_creditos(True)
        print(ana.saldo)
    except TypeError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um TypeError")
    try:
        ana.utilizar_creditos(150)
        print(ana.saldo)
    except ValueError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um ValueError")

    ana.receber_creditos(100)

    bruno = Cliente("Bruno", 50)
    ana.transferir(bruno, 30)
    print(ana.saldo)
    print(bruno.saldo)
    try:
        ana.transferir(bruno, 200)
    except (ValueError, TypeError) as e:
        print(e)
    else:
        raise AssertionError("Era esperado um TypeError ou um ValueError")
    try:
        ana.transferir(bruno, -5)
    except (ValueError, TypeError) as e:
        print(e)
    else:
        raise AssertionError("Era esperado um TypeError ou um ValueError")
    try:
        ana.transferir(ana, 30)
    except (ValueError, TypeError) as e:
        print(e)
    else:
        raise AssertionError("Era esperado um TypeError ou um ValueError")
    marcio = ClienteComFalha("Márcio", 1000)
    try:
        ana.transferir(marcio, 30)
    except RuntimeError as erro:
        print(erro)
    else:
        raise AssertionError("Era esperado um RuntimeError")


def teste2():
    ana = Cliente("Ana", 100)
    bruno = Cliente("Bruno", 50)

    soma_original_ana_bruno = ana.saldo + bruno.saldo

    ana.transferir(bruno, 30)

    soma_pos_tranferencia_ana_bruno = ana.saldo + bruno.saldo

    assert soma_original_ana_bruno == soma_pos_tranferencia_ana_bruno

    try:
        ana.transferir(bruno, 200)
    except ValueError as e:
        print(e)
    else:
        raise AssertionError("Era esperado um ValueError")


def teste3():
    ana = Cliente("Ana", 100)
    bruno = ClienteComFalhaDepois("Bruno", 50)
    try:
        ana.transferir(bruno, 30)
    except RuntimeError as erro:
        print(erro)
    else:
        raise AssertionError("Era esperado um RuntimeError")

    print("Saldo Ana:", ana.saldo)
    print("Saldo Bruno:", bruno.saldo)
    print("Total:", ana.saldo + bruno.saldo)

    assert ana.saldo + bruno.saldo == 150


teste3()
