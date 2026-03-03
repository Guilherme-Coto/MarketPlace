class Encomenda:
    _contador_global = 1

    def __init__(self, data, total):
        self.id = Encomenda._contador_global
        self.data = data
        self.produtos = []
        self.total = total
        Encomenda._contador_global += 1

    def adiciona_produto(self, produto, quantidade, preco):
        self.produtos.append((produto, quantidade, preco)) #insere o tuplo (nome_produto, quantidade, preço_momento) na encomenda

    def produtos_da_encomenda(self):
        return self.produtos     