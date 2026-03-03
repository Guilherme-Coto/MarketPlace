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
    
    def obter_nome_cliente(self):
        return self.nome
    
    def obter_email(self):
        return self.email
    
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
        
    def obter_carrinho(self):
        return self.carrinho
    
    #função que retorna os produtos do carrinho
    def quantidade_produtos_carrinho(self):
        return len(self.carrinho.keys())

    #função que retorna a quantidade somada dos produtos do carrinho
    def quantidade_carrinho(self):
        return sum(self.carrinho.values())
    
    #função que esvazia o carrinho do cliente
    def esvazia_carrinho(self):
        self.carrinho = {}