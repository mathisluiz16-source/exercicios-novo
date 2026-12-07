class Aluno:
    def __init__(self, nome, idade, peso_kg, mensalidade):
        self.nome = nome
        self.idade = idade
        self.peso_kg = peso_kg
        self.mensalidade = mensalidade

    # --- nome: 3 a 80 caracteres ---
    @property
    def nome(self):
        return self.__nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str):
            raise TypeError("O nome deve ser uma string.")
        valor = valor.strip()
        if not 3 <= len(valor) <= 80:
            raise ValueError("O nome deve ter entre 3 e 80 caracteres.")
        self.__nome = valor

    # --- idade: inteiro entre 14 e 80 ---
    @property
    def idade(self):
        return self.__idade

    @idade.setter
    def idade(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, int):
            raise TypeError("A idade deve ser um inteiro.")
        if not 14 <= valor <= 80:
            raise ValueError("A idade deve estar entre 14 e 80.")
        self.__idade = valor

    # --- peso_kg: float maior que 0 ---
    @property
    def peso_kg(self):
        return self.__peso_kg

    @peso_kg.setter
    def peso_kg(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("O peso deve ser numérico.")
        if valor <= 0:
            raise ValueError("O peso deve ser maior que 0.")
        self.__peso_kg = float(valor)

    # --- mensalidade: float maior que 0 ---
    @property
    def mensalidade(self):
        return self.__mensalidade

    @mensalidade.setter
    def mensalidade(self, valor):
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError("A mensalidade deve ser numérica.")
        if valor <= 0:
            raise ValueError("A mensalidade deve ser maior que 0.")
        self.__mensalidade = float(valor)

    # --- métodos obrigatórios ---
    def exibir_ficha(self):
        print("=" * 35)
        print("FICHA DO ALUNO")
        print("=" * 35)
        print(f"Nome:        {self.nome}")
        print(f"Idade:       {self.idade} anos")
        print(f"Peso:        {self.peso_kg:.1f} kg")
        print(f"Mensalidade: R$ {self.mensalidade:.2f}")
        print("=" * 35)

    def aplicar_desconto(self, percentual):
        if isinstance(percentual, bool) or not isinstance(percentual, (int, float)):
            raise TypeError("O percentual deve ser numérico.")
        if not 1 <= percentual <= 50:
            raise ValueError("O percentual deve estar entre 1 e 50.")
        self.mensalidade = self.mensalidade * (1 - percentual / 100)
        return self.mensalidade


# Teste
aluno = Aluno("Ana Souza", 25, 62.5, 150.0)
aluno.exibir_ficha()
aluno.aplicar_desconto(10)
print(f"Nova mensalidade: R$ {aluno.mensalidade:.2f}")  # R$ 135.00