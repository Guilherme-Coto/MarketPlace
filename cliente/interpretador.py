
class Interpretador:
    '''
    Esta classe é a responsável por interpretar as respostas do servidor e devolver de uma 
    maneira legível ao cliente.
    '''

    def __init__(self):
        self.HANDLERS = {
            20100 : self._resposta_cria_categoria,
            20200 : self._resposta_lista_categoria,
            20300 : self._resposta_remove_categoria,
            20400 : self._resposta_cria_produto,
            20500 : self._resposta_lista_produtos,
            20600 : self._resposta_aumenta_stock_produto, #aqui falta um argumento
            20700 : self._resposta_atualiza_preco_produto, #aqui falta um argumento
            20800 : self._resposta_cria_cliente,
            20900 : self._resposta_lista_clientes,
            21000 : self._resposta_adiciona_produto_carrinho,
            21100 : self._resposta_remove_produto_carrinho,
            21200 : self._resposta_lista_carrinho, 
            21300 : self._resposta_checkout_carrinho, #aqui devolve com argumento mas nao usa
            21400 : self._resposta_lista_encomendas    
        }

    def _resposta_cria_categoria(self,resposta):
        return f"Categoria {resposta[0][0]} criada com sucesso."

    def _resposta_lista_categoria(self, resposta):
        categorias = resposta[0][0]

        nr_total_categorias = len(categorias) #a partir do tamnaho da linha obtem-se o numero de categorias
        nr_total_produtos = 0
        for c in categorias:
            nr_total_produtos += c.obter_numero_produtos() #para cada categoria existente na lista obtem-se o número de produtos que lhe é associada

        if nr_total_categorias == 0: #caso não haja categorias na loja
            res = "Sem Categorias"
        else:
            res = f"\nTotal Categorias: {nr_total_categorias} \nTotal Produtos: {nr_total_produtos}\n"
            for c in categorias:
                res2 = f"\n{c.obter_id()} - {c.obter_nome()} ({c.obter_numero_produtos()} produtos);" #para cada categoria chama-se os métodos da classe que se deseja
                res += res2

        return res

    def _resposta_remove_categoria(self, resposta):
        return f"Categoria {resposta[0][0]} removida com sucesso."
            
    def _resposta_cria_produto(self, resposta):
        return f"Produto {resposta[0][0]} criado com sucesso."

    def _resposta_lista_produtos(self, resposta):
        produtos  = resposta[0][0]
        quantidade_total_produtos = resposta[1]
        nr_total_produtos = len(produtos) #a partir do tamnaho da lista dos produtos obtem-se o numero total dos produtos

        if nr_total_produtos == 0: #caso não haja produtos na loja
            res = "Sem Produtos"
        else:
            res = f"\nTotal Produtos: {nr_total_produtos}\nTotal Quantidade: {quantidade_total_produtos}\n"
            for p in produtos:
                res2 = f"\n{p.obter_id()} - {p.obter_nome_produto()} ({p.obter_categoria()}, {p.obter_preco():.2f} euros, {p.obter_quantidade()} unidades);" #para cada produto chama-se os métodos da classe que se deseja
                res += res2

        return res


    def _resposta_aumenta_stock_produto(self, resposta): 
        pass

    def _resposta_atualiza_preco_produto(self, resposta):
        pass
        #return f"Stock do produto {produto} aumentado em {delta_quantidade} unidades com sucesso."

    def _resposta_cria_cliente(self, resposta):
        pass

    def _resposta_lista_clientes(self, resposta):
        pass

    def _resposta_adiciona_produto_carrinho(self, resposta):
        pass

    def _resposta_remove_produto_carrinho(self, resposta):
        pass

    def _resposta_lista_carrinho(self, resposta):
        pass

    def _resposta_checkout_carrinho(self, resposta):
        return f"Checkout de carrinho de compras efetuado com sucesso. Encomenda criada com sucesso a partir do carrinho."

    def _resposta_lista_encomendas(self, resposta):
        pass
    
    def _resposta_erro_generico(self, resposta):
        return resposta[0]
    

    def recebe_resposta(self, resposta):        
        try:
            if 30000 <= resposta[0] < 40000:
                return self._resposta_erro_generico(resposta[1])
            else:
                output = self.HANDLERS[resposta[0]](resposta[1:]) #vai chamar a função que processa o output
                return output
        except:
            print("Erro (modo de erro temporário)")
            
        return None