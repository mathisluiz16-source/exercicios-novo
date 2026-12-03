class Nome:
    def __init__(self, nome):
        self.nome = nome

        def alterar_nome(self, novo_nome):
            if len(novo_nome) > 100:
                print("O nome não pode ter mais de 100 caracteres.")
            elif len(novo_nome) < 2:
                print("nome precisa ter no minimo 2 caracteres.")
            else:
                self.nome = novo_nome
                