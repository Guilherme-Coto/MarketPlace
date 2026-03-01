class Produto:
    _contador_global = 1

    def __init__(self, nome_produto, nome_categoria, preco, quantidade):
        self.id = Produto._contador_global
        self._nome_produto = nome_produto
        self._nome_categoria = nome_categoria
        self.preco = preco
        self.quantidade = quantidade
        Produto._contador_global += 1
