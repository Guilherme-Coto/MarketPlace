#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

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
            20600 : self._resposta_aumenta_stock_produto,
            20700 : self._resposta_atualiza_preco_produto, 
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
        return f"Stock do produto {resposta[0][0]} aumentado em {resposta[1]} unidades com sucesso."
    
    def _resposta_atualiza_preco_produto(self, resposta):
        print(f"1) {resposta}")
        return f"O preço do produto {resposta[0][0]} foi atualizado para {resposta[1]} com sucesso."

    def _resposta_cria_cliente(self, resposta):
        return f"Cliente criado com sucesso com identificador único {resposta[0][0].obter_id()}"

    def _resposta_lista_clientes(self, resposta):
        clientes = resposta[0][0]

        nr_clientes = len(clientes)
        if nr_clientes == 0:
            res = "Sem Clientes" #caso a loja retorne 0 clientes
        else:
            res = f"Total Clientes: {nr_clientes}\n"
            for c in clientes:
                res += f"\n{c.obter_id()} - {c.obter_nome_cliente()} ({c.obter_email()});"
        return res

    def _resposta_adiciona_produto_carrinho(self, resposta):
        return f"Produto {resposta[0][0]} adicionado com sucesso ao carrinho."

    def _resposta_remove_produto_carrinho(self, resposta):
        return f"Produto {resposta[0][0]} removido com sucesso do carrinho de compras."

    def _resposta_lista_carrinho(self, resposta):
        nr_total_produtos = resposta[1]
        if(nr_total_produtos == 0): #caso tenha 0 produtos no carrinho
            return "Carrinho vazio."
        
        carrinho = resposta[0][0]
        nr_quantidade_total = resposta[2]
        preco_total = resposta[3]

        res = f"Total Produtos: {nr_total_produtos}\nTotal Quantidade; {nr_quantidade_total}\nTotal Preço: {preco_total:.2f} euros\n"        

        for entrada in carrinho:
            res += "\n" + entrada

        return res

    def _resposta_checkout_carrinho(self, resposta):
        return f"Checkout de carrinho de compras efetuado com sucesso. Encomenda criada com sucesso a partir do carrinho."

    def _resposta_lista_encomendas(self, resposta):
        encomendas = resposta[0][0]
        cliente = resposta[1]
        categorias_top = resposta[2]
        total_produtos = resposta[3]
        total_preco = resposta[4]

        res = f"\nCliente: {cliente.obter_nome_cliente()} {cliente.obter_email()}\n"
        res += f"Total Encomendas: {len(encomendas)}\n"
        res += f"Total Produtos: {total_produtos}\n"
        res += f"Total Preço: {total_preco}\n"
    
        #as encomendas vão ter pelo menos uma categoria top
        res += f"Categoria Top: {categorias_top[0]}"

        #caso hajam mais, vão ser listas
        if(len(categorias_top) > 1):
            for ct in categorias_top[1:]:
                res += f", {ct}"

        res += "\n\n"

        for e in encomendas:
            res += e

        return res
    
    def _resposta_erro(self, resposta):
        return resposta[0]
    

    def recebe_resposta(self, resposta):        
        try:
            if 30000 <= resposta[0] < 40000:
                return self._resposta_erro(resposta[1])
            else:
                print(f"1) {resposta}")
                output = self.HANDLERS[resposta[0]](resposta[1:]) #vai chamar a função que processa o output
                return output
        except:
            print("Erro (modo de erro temporário)")
            
        return None
    
