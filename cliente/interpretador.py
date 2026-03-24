
class Interpretador:
    '''
    Esta classe é a responsável por interpretar as respostas do servidor e devolver de uma 
    maneira legível ao cliente.
    '''

    def __init__(self):
        self.HANDLERS = {
            20100 : self._resposta_cria_categoria,
            20200 : self._resposta_lista_categoria
        }

    def _resposta_cria_categoria(self,resposta):
        return f"Categoria {resposta[0]} criada com sucesso."

    def _resposta_lista_categoria(self, resposta):
        return f"Categoria {resposta[0]} removida com sucesso."

    def _resposta_remove_categoria(self, resposta):
        pass
    
    def recebe_resposta(self, resposta):        
        try:
            output = self.HANDLERS[resposta[0]](resposta[1]) #vai chamar a função que processa o output
            return output
        except:
            print("Erro (modo de erro temporário)")
            
        return None
    
