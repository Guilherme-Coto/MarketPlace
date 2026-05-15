#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from datetime import datetime
from copy import copy
from shared.utilities import normalizar_nome

from servidor.categoria import Categoria
from servidor.cliente import Cliente
from servidor.produto import Produto
from servidor.encomenda import Encomenda
from shared.excepcoes_shared import *



class Loja:

    def __init__(self):
        self._categorias = {}
        self._clientes = {}
        self._produtos = {}
        self._encomendas = {}
        self.insere_clientes_iniciais() #chama a função dos clientes quando a loja é iniciada

    def reset(self): 
        Categoria._contador_global = 1
        # TODO: MUITO IMPORTANTE Completar esta funcao para Testes Unitários puderem executar sem problemas
        Produto._contador_global = 1
        Cliente._contador_global = 1
        Encomenda._contador_global = 1
        self._categorias = {}
        self._clientes = {}
        self._produtos = {}
        self._encomendas = {}
        self.insere_clientes_iniciais() #chama a função dos clientes quando a loja é iniciada


    def atualiza(self):
        ids_categorias = list(self._categorias.keys())
        if len(ids_categorias) > 0:
            Categoria._contador_global = ids_categorias[-1] + 1

        ids_produto = list(self._produtos.keys())
        if len(ids_produto) > 0:
            Produto._contador_global = ids_produto[-1] + 1

        ids_cliente = list(self._clientes.keys())
        if len(ids_cliente) > 0:
            Cliente._contador_global = ids_cliente[-1] + 1

        ids_encomendas = list(self._encomendas.keys())
        if len(ids_encomendas) > 0:
            Encomenda._contador_global = ids_encomendas[-1] + 1

    def validar_nome(self, nome):
        if nome == "":
            raise NomeCategoriaVazio(nome)
        try: 
            float(nome)
            raise NomeCategoriaInvalido(nome)
        except ValueError:
            return nome
    # -----------------------------
    # Categorias
    # -----------------------------
    def criar_categoria(self, nome):
        nome = normalizar_nome(nome)
        nome = self.validar_nome(nome)
        if self.obter_id_categoria(nome) is not None:
            raise CategoriaJaExiste(nome)
        categoria = Categoria(nome)
        self._categorias[categoria.id_categoria] = categoria
        return categoria
    
    def obter_id_categoria(self, nome): 
        for c in self._categorias.values(): 
            if nome == c.nome: 
                return c.id_categoria
        return None
    
    #função auxiliar para facilitar o acesso ao id de um produto
    def obter_id_produto(self, nome):
        for p in self._produtos.values():
            if nome == p._nome_produto:
                return p.id_produto
        return None

    #função que lista as categorias que existem na loja
    def listar_categorias(self):
        ordem_id_categoria = []
        for c in self._categorias.values():
            ordem_id_categoria.append(c.id_categoria) #adiciona a uma lista o id de cada categoria existente

        ordem_id_categoria.sort() #organiza a lista de ids
        categorias_ordenadas = []
        for id_categoria in ordem_id_categoria:
            categorias_ordenadas.append(self._categorias[id_categoria]) #põe por ordem dos ids previamente organizados as categorias que lhes são associadas

        return categorias_ordenadas
    
    #função que remove uma categoria 
    def remover_categoria(self, nome):
        nome = normalizar_nome(nome) #normaliza o nome dado para a categoria de forma a evitar erros
        nome = self.validar_nome(nome)
        if self.obter_id_categoria(nome) is None:
            raise CategoriaNaoExiste(nome) #lança exceção caso a categoria não exista
        for p in self._produtos.values():
            if p._nome_categoria == nome and p.quantidade > 0: #averigua se a categoria possui algum produto com stock/quantidade superior a zero
                raise CategoriaComProdutos(nome) #lança uma exceção por possuir stock > 0
        self._categorias.pop(self.obter_id_categoria(nome)) #remove a categoria do dicionário de categorias existente
        produtos_a_remover = []
        for c in self._produtos.values():
            if c._nome_categoria == nome:
                produtos_a_remover.append(c.id_produto)
        for id in produtos_a_remover:
            self._produtos.pop(id)
        return nome
    
    #------------------------------
    # Produtos
    #------------------------------

    #função que cria produtos associados a uma categoria com um preço e uma quantidade definidas
    def criar_produto(self, nome_produto, nome_categoria, preco, quantidade):
        nome_produto = normalizar_nome(nome_produto) #normaliza o nome dado para o produto de forma a evitar erros
        nome_categoria = normalizar_nome(nome_categoria) #normaliza o nome dado para a categoria de forma a evitar erros
        preco = round(preco, 2) #arredonda números evitando casos como 3.141592...

        if self.obter_id_categoria(nome_categoria) is None:
            raise CategoriaNaoExiste(nome_categoria) #lança uma exceção caso a categoria não exista

        if self.obter_id_produto(nome_produto) is not None:
            print("O PRODUTO JA EXISTE")
            raise ProdutoJaExiste(nome_produto) #lança uma exceção caso o produto já exista

        if nome_produto == "":
            raise NomeProdutoInvalido(nome_produto)

        if preco <= 0:
            raise PrecoInvalido #lança uma exceção caso o valor do preço intoduzido seja menor ou igual a zero
        if quantidade < 0:
            raise QuantidadeInvalida #lança uma exceção caso o valor da quantidade intoduzida seja menor que zero

        cria_produto = Produto(nome_produto, nome_categoria, preco, quantidade)
        self._produtos[cria_produto.id_produto] = cria_produto #associa a um id o produto criado
        self._categorias[self.obter_id_categoria(nome_categoria)].adicionar_numero_produtos() #adiciona o produto ao número de produtos existente da categoria associada
        return nome_produto
    
    #lista os produtos que existem na loja
    def listar_produtos(self):
        ordem_id_produtos = []
        for p in self._produtos.values():
            ordem_id_produtos.append(p.id_produto) #adiciona a uma lista o id de cada produto existente

        ordem_id_produtos.sort() #organiza a lista de ids
        produtos_ordenados = []
        quantidade_total_produtos = 0

        for id_produto in ordem_id_produtos:
            produtos_ordenados.append(self._produtos[id_produto]) #põe por ordem dos ids previamente organizados os produtos que lhes são associados
            quantidade_total_produtos += self._produtos[id_produto].quantidade #adiciona à quantidade total de produtos a quantidade corresponde a cada produto

        return produtos_ordenados, quantidade_total_produtos
    
    #função que aumenta o stock de um determinado produto
    def aumentar_stock(self, nome_produto, delta_quantidade):
        nome_produto = normalizar_nome(nome_produto) #normaliza o nome dado para o produto de forma a evitar erros
        
        if delta_quantidade <= 0:
            raise ValorIncrementoInvalido(delta_quantidade) #lança uma exceção caso a quantidade introduzida seja menor ou igual a zero

        if self.obter_id_produto(nome_produto) is None:
            raise ProdutoNaoExiste(nome_produto) #lança uma exceção cado o produto não exista

        self._produtos[self.obter_id_produto(nome_produto)].quantidade += delta_quantidade #adiciona ao stock a quantidade adicional introduzida
        return nome_produto

    #função que atualiza o preço de um determindao produto
    def atualizar_preco(self, nome_produto, novo_preco):
        nome_produto = normalizar_nome(nome_produto) #normaliza o nome dado para o produto de forma a evitar erros
        novo_preco = round(novo_preco, 2) #arredondar numeros evitando casos com 3.141592...
        
        if self.obter_id_produto(nome_produto) is None:
            raise ProdutoNaoExiste(nome_produto) #lança uma exceção cado o produto não exista
        
        if novo_preco <= 0:
            raise PrecoInvalido(novo_preco) #lança uma exceção caso o preço introduzido seja menor ou igual a zero

        self._produtos[self.obter_id_produto(nome_produto)].preco = novo_preco #associa o valor do novo preço à variável de preço do produto
        return nome_produto

    #------------------------------
    # Clientes
    #------------------------------

    #função responsável por criar um novo cliente (faz o retorno do mesmo)
    def criar_cliente(self, nome, email, password):
        if nome == "":
                raise NomeClienteInvalido()
        try:
            float(nome)
            raise NomeClienteInvalido()
        except ValueError:
            if self.obter_id_cliente(email) is not None:
                #verificar esta linha depois se é preciso implementar a exceção nova ou usar esta com a mensagem
                raise EmailJaExiste()
            
            if email == "" or "@" not in email:
                raise EmailInvalido()
            if password == "":
                raise PasswordInvalida()

            nome = normalizar_nome(nome) #normalização do nome do cliente

            cliente = Cliente(nome, email, password)
            self._clientes[cliente.id_cliente] = cliente
            return cliente

    #função que retorna o id do cliente com base no email
    def obter_id_cliente(self, email):
        for c in self._clientes.values():
            if c.email.lower() == email.lower(): #compara os emails em minusculas
                return c.obter_id
        return None
    
    #função que lista os clientes que estão na loja
    def listar_clientes(self):
        ordem_id_clientes = []
        for c in self._clientes.values():
            ordem_id_clientes.append(c.id_cliente) #insere na lista os ids dos clientes
        
        ordem_id_clientes.sort() #ordena os ids dos clientes
        clientes_ordenados = []
        for id_cliente in ordem_id_clientes:
            clientes_ordenados.append(self._clientes[id_cliente]) #adiciona à lista os clientes pela ordem do id

        return clientes_ordenados

    #função que retorna um objeto do tipo cliente com base no id
    def obter_cliente_pelo_id(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        return self._clientes[id_cliente] 

    #função que verifica se um cliente existe
    def verifica_cliente(self, id_cliente):
        return int(id_cliente) in self._clientes.keys() #verifica se o id está nas chaves

    #------------------------------
    # Carrinho (dos clientes)
    #------------------------------

    #função que adiciona um produto com a respetiva quantidade ao carrinho de um cliente
    def adicionar_produto_carrinho(self, id_cliente, nome, quantidade):
        nome = normalizar_nome(nome)

        if quantidade <= 0:
            raise QuantidadeInvalida(quantidade) #lança uma exceção se a quantidade for inválida
        id_p = self.obter_id_produto(nome)

        if id_cliente not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        if id_p is not None: 
            if self._produtos[id_p].quantidade - quantidade >= 0: #verifica stock
                self._produtos[id_p].quantidade -= quantidade
                self._clientes[id_cliente].adiciona_produto_carrinho(nome, quantidade)
                return nome
            else: 
                raise StockInsuficiente(quantidade) #lança uma exceção caso o stock deste produto esteja indisponível
        else:
            raise ProdutoNaoExiste(nome) #lança uma exceção caso o produto não exista

    #função que remove um produto do carrinho de um cliente
    def remover_produto_carrinho(self, id_cliente, nome):
        nome = normalizar_nome(nome)
        
        id_p = self.obter_id_produto(nome) #obtém do id do produto a remover

        if id_cliente not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        if id_p is not None:
            quantidade = self._clientes[id_cliente].remover_produto_carrinho(nome) #vai remover o produto do carrinho do cliente
            if(quantidade == 0): #caso a função retorne 0 é porque não conseguiu remover nada do carrinho 
                raise ProdutoNaoNoCarrinho(nome) #lança uma exceção de produto não encontrado no carrinho
            self._produtos[id_p].quantidade += quantidade    
            return nome 
        else:
            raise ProdutoNaoExiste(nome) #lança uma exceção caso o produto não exista
    
    #função que lista o carrinho de um determinado cliente
    def lista_carrinho(self, id_cliente):
        if id_cliente not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        carrinho = self._clientes[id_cliente].obter_carrinho()

        lista_carrinho = []

        for c in carrinho.keys(): 
            id_p = self.obter_id_produto(c)
            produto = self._produtos[id_p] #produto desta entrada do carrinho
            categoria = produto._nome_categoria #categoria
            #alterar isto para o processador.py -------- dunder
            lista_carrinho.append(f"{id_p} - {c} ({self.obter_id_categoria(categoria)}-{categoria}, {produto.preco} euros, {carrinho[c]} unidades);")

        return lista_carrinho
    
    #função que retorna a quantidade de produtos no carrinho de um cliente
    def obter_quantidade_produtos_carrinho(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        return self._clientes[id_cliente].quantidade_produtos_carrinho()
    
    #função que retorna a quantidade total no carrinho de um cliente
    def obter_quantidade_carrinho(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        return self._clientes[id_cliente].quantidade_carrinho()
    
    #função que retorna o valor em euros total do carrinho de um cliente
    def obter_valor_total_carrinho(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        carrinho = self._clientes[id_cliente].obter_carrinho()
        preco = 0.0

        for c in carrinho.keys():
            preco += carrinho[c] * self._produtos[self.obter_id_produto(c)].preco #quantidade * preço

        return preco

    #------------------------------
    # Encomendas
    #------------------------------

    #função que faz o checkout do carrinho de um cliente e transforma em uma encomenda    
    def checkout_carrinho_cliente(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
        
        if(self._clientes[id_cliente].quantidade_produtos_carrinho() == 0):
            raise CarrinhoVazio() #lança uma exceção caso o carrinho do cliente esteja vazio
        if (self._clientes[id_cliente].quantidade_produtos_carrinho() < 0):
            raise QuantidadeCarrinhoInvalida()

        carrinho = self._clientes[id_cliente].obter_carrinho()
        soma = self.obter_valor_total_carrinho(id_cliente) #calcula o preço total do carrinnho

        encomenda = Encomenda(id_cliente, datetime.now(), soma)

        for c in carrinho.keys():
            produto = copy(self._produtos[self.obter_id_produto(c)]) #faz uma cópia do produto e das suas variáveis 
            produto.definir_quantidade(carrinho[c]) #define a quantidade pedida na encomenda
            encomenda.adiciona_produto(produto) 

        self._clientes[id_cliente].esvazia_carrinho() #esvazia o carrinho do cliente    
        self._encomendas[encomenda.obter_id()] = encomenda

    #função que lista todas as encomendas de um cliente
    def lista_encomenda(self, id_cliente):
        if int(id_cliente) not in self._clientes.keys():
            raise ClienteNaoExiste() #exceção caso o cliente não exista
    
        encomendas_cliente = [] #lista vazia que vai ser retornada com as encomendas deste cliente

        for e in self._encomendas.keys():
            if self._encomendas[e].id_cliente == id_cliente: 
                encomendas_cliente.append(self._encomendas[e] )

        return encomendas_cliente
    
    #função que retorna o total de produtos de todas as encomendas de um cliente
    def total_produtos_encomendas_cliente(self, id_cliente):
        #não existe verificação do cliente existir uma vez que é feita na função "lista_encomenda"
        encomendas_clientes = self.lista_encomenda(id_cliente) 
        total_produtos = 0
        produtos_ja_vistos = [] #lista que guarda os produtos já verificados para não existirem duplicados

        for e in encomendas_clientes:
            for p in e.produtos_da_encomenda(): 
                if p.obter_nome_produto() not in produtos_ja_vistos: #só vai incrementar caso o produto não esteja na lista
                    produtos_ja_vistos.append(p.obter_nome_produto())
                    total_produtos += 1
                    
        return total_produtos
    
    #função que retorna o preço total das encomendas de um cliente
    def total_preco_encomendas_cliente(self, id_cliente):
        #não existe verificação do cliente existir uma vez que é feita na função "lista_encomenda"
        encomendas_clientes = self.lista_encomenda(id_cliente)
        preco_total = 0

        for e in encomendas_clientes:
            for p in e.produtos_da_encomenda():
                preco_total += p.obter_preco() * p.obter_quantidade()
        
        return preco_total
    
    #função que retorna a quantidade total de produtos de uma encomenda
    def quantidade_produtos_encomenda(self, id_encomenda):
        quantidade_total = 0

        for p in self._encomendas[id_encomenda].produtos_da_encomenda():
            quantidade_total += p.obter_quantidade()

        return quantidade_total

    #função que retorna as top categorias de produtos das encomendas de um cliente
    def categoria_top_encomendas_cliente(self, id_cliente):
        try:
            #não existe verificação do cliente existir uma vez que é feita na função "lista_encomenda"
            encomendas_clientes = self.lista_encomenda(id_cliente)
            lista_categorias = {} #este dicionário vai guardar {"categoria" : "numero_produtos", ...}
            
            for e in encomendas_clientes:
                for p in e.produtos_da_encomenda():
                    #caso não esteja ainda na lista de categorias cria uma nova entrada
                    if p.obter_categoria() not in lista_categorias.keys():
                        lista_categorias[p.obter_categoria()] = p.obter_quantidade()
                    else:
                        lista_categorias[p.obter_categoria()] += p.obter_quantidade()

            categorias = [] #vai guardar as top categorias
            categorias.append(list(lista_categorias.keys())[0]) #adiciona uma categoria inicial

            for l in list(lista_categorias.keys())[1:]:
                if lista_categorias[l] > lista_categorias[categorias[0]]: #caso o valor seja maior que o top atual substitui
                    categorias = [] #limpa a lista
                    categorias.append(l)
                elif lista_categorias[l] == lista_categorias[categorias[0]]: #caso seja igual, coloca na lista
                    categorias.append(l)

            return categorias    
        except:
            raise ErroGeralListarEncomendas
    
    #função que insere os quatro tipos de clientes iniciais
    def insere_clientes_iniciais(self):
        anonimo = Cliente("Anonimo", "anonimo@gmail.com", "123", 0)
        cliente = Cliente("Registado", "registado@gmail.com", "123", 1)
        funcionario = Cliente("Funcionário", "funcionario@gmail.com", "123", 2)
        administrador = Cliente("Administrador", "administrador@gmail.com", "123", 3)

        self._clientes[anonimo.id_cliente] = anonimo
        self._clientes[cliente.id_cliente] = cliente
        self._clientes[funcionario.id_cliente] = funcionario
        self._clientes[administrador.id_cliente] = administrador