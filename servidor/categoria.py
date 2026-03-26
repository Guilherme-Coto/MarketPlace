#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

class Categoria:
    _contador_global = 1

    def __init__(self, nome):
        self.id_categoria = Categoria._contador_global
        self.nome = nome
        self._numero_produtos = 0
        Categoria._contador_global += 1

    def obter_id(self): 
        return self.id_categoria
    
    def obter_nome(self):
        return self.nome

    def obter_numero_produtos(self):
        return self._numero_produtos

    def adicionar_numero_produtos(self):
        self._numero_produtos += 1
