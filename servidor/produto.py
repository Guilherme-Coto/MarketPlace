#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

class Produto:
    _contador_global = 1

    def __init__(self, nome_produto, nome_categoria, preco, quantidade):
        self.id_produto = Produto._contador_global
        self._nome_produto = nome_produto
        self._nome_categoria = nome_categoria
        self.preco = preco
        self.quantidade = quantidade
        Produto._contador_global += 1

    def obter_id(self):
        return self.id_produto

    def obter_categoria(self):
        return self._nome_categoria

    def obter_preco(self):
        return self.preco

    def obter_quantidade(self):
        return self.quantidade

    def obter_nome_produto(self):
        return self._nome_produto
    
    #Esta função define a quantidade exata do produto
    def definir_quantidade(self, quantidade):
        self.quantidade = quantidade