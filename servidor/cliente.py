#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

class Cliente:
    _contador_global = 1

    def __init__(self, nome, email, password, tipo_perfil=1):
        self.id_cliente = Cliente._contador_global
        self.nome = nome
        self.email = email
        self.password = password
        self.carrinho = {} #carrinho do cliente
        self.tipo_perfil = tipo_perfil #por defeito o tipo de perfil vai ser cliente 
        Cliente._contador_global += 1

    #função que retorna o id do cliente
    def obter_id(self): 
        return self.id_cliente
    
    #função que retorna o nome do cliente
    def obter_nome_cliente(self):
        return self.nome
    
    #função que retorna o email do cliente
    def obter_email(self):
        return self.email

    #função que adiciona um produto com a quantidade desejada ao carrinho
    #estes valores já vem verificados da loja    
    def adiciona_produto_carrinho(self, produto, quantidade):
        if produto in self.carrinho.keys():
            self.carrinho[produto] += quantidade
        else:
            self.carrinho[produto] = quantidade
    
    #função que remove um produto do carrinho
    #estes valores já vem verificados da loja 
    def remover_produto_carrinho(self, produto):
        if produto in self.carrinho.keys():
            return self.carrinho.pop(produto)
        else:
            return 0
        
    #função que retorna o carrinho do cliente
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