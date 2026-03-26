#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

class Encomenda:
    _contador_global = 1

    def __init__(self, id_cliente, data, total):
        self.id_encomenda = Encomenda._contador_global
        self.id_cliente = id_cliente
        self.data = data
        self.produtos = []
        self.total = total
        Encomenda._contador_global += 1

    #função que retorna o id da encomenda
    def obter_id(self):
        return self.id_encomenda

    #função que retorna a data da encomenda
    def obter_data(self):
        return self.data

    #função que adiciona um produto à encomenda
    def adiciona_produto(self, produto):
        self.produtos.append(produto)

    #função que retorna os produtos da encomenda
    def produtos_da_encomenda(self):
        return self.produtos     