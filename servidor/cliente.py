class Cliente:
    _contador_global = 1

    def __init__(self, nome, email, password):
        self.id = Cliente._contador_global
        self.nome = nome
        self.email = email
        self.password = password
        self.carrinho = {} #carrinho do cliente
        Cliente._contador_global += 1

    def obter_id(self): 
        return self.id
    
    def adiciona_produto_carrinho(self, produto, quantidade):
        #aqui suponho que o produto já vem verificado mas perguntar se é necessário colocar no contrato da função
        if produto in self.carrinho.keys():
            self.carrinho[produto] += quantidade
        else:
            self.carrinho[produto] = quantidade
    
    def remover_produto_carrinho(self, produto):
        if produto in self.carrinho.keys():
            return self.carrinho.pop(produto)
        else:
            return 0