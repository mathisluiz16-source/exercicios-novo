class Produto:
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


class ProdutoDigital(Produto):
    def __init__(self, nome, preco, estoque, tamanho_arquivo, formato_arquivo):
        super().__init__(nome, preco, estoque)
        self.__tamanho_arquivo = tamanho_arquivo
        self.__formato_arquivo = formato_arquivo

    def get_tamanho_arquivo(self):
        return self.__tamanho_arquivo

    def get_formato_arquivo(self):
        return self.__formato_arquivo

    def set_tamanho_arquivo(self, tamanho_arquivo):
        if tamanho_arquivo > 0:
            self.__tamanho_arquivo = tamanho_arquivo
        else:
            raise ValueError("O tamanho do arquivo deve ser positivo.")

    def exibir_informacoes(self):
        super().exibir_informacoes()
        print(f"Tamanho do arquivo: {self.__tamanho_arquivo} MB")
        print(f"Formato do arquivo: {self.__formato_arquivo}")



p1 = Produto("arroz", 21, 4)
p2 = Produto("feijão", 7, 10)
p3 = Produto("televisão",3000,30)
p4 = ProdutoDigital("Curso de Python", 100, 50, 500, "PDF")

p1.set_garantia_meses(12)
p2.set_garantia_meses(6)
p3.set_garantia_meses(6)
p4.set_garantia_meses(12)
    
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
p3 = Produto("televisão", 3000, 30)
p3.exibir_informacoes()

p4.exibir_informacoes()    
