
class Conta:
    def __init__(self, titular: str, saldo: float = 0.0):
        if saldo < 0:
            raise ValueError("O saldo inicial não pode ser negativo.")
        self.__titular = titular
        self.__saldo = float(saldo)

    # Método protegido: as subclasses usam para alterar o saldo,
    # já que o atributo __saldo é privado nesta classe.
    def _alterar_saldo(self, valor: float):
        self.__saldo += valor

    def depositar(self, valor: float):
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser positivo.")
        self._alterar_saldo(valor)

    def sacar(self, valor: float):
        if valor <= 0:
            raise ValueError("O valor do saque deve ser positivo.")
        if valor > self.__saldo:
            raise ValueError("Saldo insuficiente.")
        self._alterar_saldo(-valor)

    def get_saldo(self) -> float:
        return self.__saldo

    def get_titular(self) -> str:
        return self.__titular

    def extrato(self):
        print(f"Titular: {self.__titular}")
        print(f"Saldo: R$ {self.__saldo:.2f}")


class ContaCorrente(Conta):
    def __init__(self, titular: str, saldo: float = 0.0, limite: float = 0.0):
        super().__init__(titular, saldo)
        if limite < 0:
            raise ValueError("O limite não pode ser negativo.")
        self.__limite = float(limite)

    def sacar(self, valor: float):
        if valor <= 0:
            raise ValueError("O valor do saque deve ser positivo.")
        if self.get_saldo() + self.__limite < valor:
            raise ValueError("Saldo mais limite insuficiente.")
        self._alterar_saldo(-valor)

    def get_limite(self) -> float:
        return self.__limite

    def extrato(self):
        super().extrato()
        limite_disponivel = self.get_saldo() + self.__limite
        print(f"Limite total: R$ {self.__limite:.2f}")
        print(f"Limite disponível: R$ {limite_disponivel:.2f}")


class ContaPoupanca(Conta):
    def __init__(self, titular: str, saldo: float = 0.0, taxa_rendimento: float = 0.5):
        super().__init__(titular, saldo)
        if not 0.1 <= taxa_rendimento <= 5.0:
            raise ValueError("A taxa de rendimento deve estar entre 0.1% e 5.0%.")
        self.__taxa_rendimento = float(taxa_rendimento)

    def render(self) -> float:
        rendimento = self.get_saldo() * self.__taxa_rendimento / 100
        self._alterar_saldo(rendimento)
        return rendimento

    def get_taxa_rendimento(self) -> float:
        return self.__taxa_rendimento

    def extrato(self):
        super().extrato()
        print(f"Taxa de rendimento: {self.__taxa_rendimento:.2f}% ao mês")


# ---------- Demonstração ----------
if __name__ == "__main__":
    cc = ContaCorrente("Ana", saldo=100.0, limite=200.0)
    cc.sacar(250.0)          # saldo fica em -150, dentro do limite
    cc.extrato()

    print()

    cp = ContaPoupanca("Bruno", saldo=1000.0, taxa_rendimento=2.0)
    cp.render()              # 1000 + 2% = 1020
    cp.extrato()