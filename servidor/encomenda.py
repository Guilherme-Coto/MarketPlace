class Encomenda:
    _contador_global = 1

    def __init__(self, id_cliente, data, total):
        self.id = Encomenda._contador_global
        self.id_cliente = id_cliente
        self.data = data
        self.produtos = []
        self.total = total
        Encomenda._contador_global += 1

    def obter_id(self):
        return self.id

    def obter_data(self):
        return self.data

    def adiciona_produto(self, produto):
        self.produtos.append(produto)

    def produtos_da_encomenda(self):
        return self.produtos     