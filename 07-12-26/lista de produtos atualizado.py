class produto:
    def __init__(self, nome, preco, estoque):
        self.__nome = ""
        self.set_nome(nome)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self._garantia_meses = 0

    def get_nome(self):
        return self.__nome

    def get_preco(self):
        return self.__preco

    def get_estoque(self):
        return self.__estoque

    def set_nome(self, nome):
        if len(nome) > 2 and len(nome) <= 100:
            self.__nome = nome
        else:
            print("O nome do produto deve ter entre 2 e 100 caracteres.")

    def set_preco(self, preco):
        if preco >= 0:
            self.__preco = preco
        else:
            raise ValueError("O preço não pode ser negativo.")

    def set_estoque(self, estoque):
        if estoque >= 0:
            self.__estoque = estoque
        else:
            raise ValueError("O estoque não pode ser negativo.")

    def set_garantia_meses(self, meses):
        if meses >= 0:
            self._garantia_meses = meses
        else:
            raise ValueError("O período de garantia não pode ser negativo.")
        
    def exibir_informacoes(self):
        print(f"Nome: {self.__nome}")
        print(f"Preço: {self.__preco}")
        print(f"Estoque: {self.__estoque}")
        print(f"Garantia: {self._garantia_meses} meses")

p1 = produto("arroz", 21, 4)
p2 = produto("feijão", 7, 10)
p3 = produto("televisão",3000,30)

p1.set_garantia_meses(12)
p2.set_garantia_meses(6)
p3.set_garantia_meses(6)
p1.exibir_informacoes()

print("-" * 20)
p1.set_preco(25)
p1.set_estoque(5)
p1.exibir_informacoes()

p2.exibir_informacoes()
p2.set_preco(8)
p2.set_estoque(12)
p2.exibir_informacoes()

p3.exibir_informacoes()
p3.set_preco(3000)
p3.set_estoque(30)
p3.set_garantia_meses(6)
p3 = produto("televisão", 3000, 30)
p3.exibir_informacoes()