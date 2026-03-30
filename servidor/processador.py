#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156


import shlex
from shared.excepcoes_shared import *
from shared.excepcoes_shared import ExcepcaoNegocio

class Processador:

    """
    Camada Processador:
    - interpreta comandos (parsing e dispatch)
    - valida sintaxe e número/tipo básico de argumentos (ex.: quantos args vieram)
    - chama a Loja para executar a lógica de negócio
    - NÃO faz validações de negócio (isso pertence à Loja / domínio)
    - traduz resultados/erros para mensagens (strings) para devolver à Camada Transporte
    - A função processar_comando() é o ponto único de entrada e é obrigatória para efeitos de avaliação.
    - Garantir que TODAS as respostas seguem rigorosamente o protocolo:
      "OK; <mensagem>"
      "NOK; <mensagem>"
    """


    def __init__(self):
        
        self.HANDLERS = {
            "CRIA_CATEGORIA": self._cmd_cria_categoria,
            "LISTA_CATEGORIAS": self._cmd_lista_categoria,
            "REMOVE_CATEGORIA": self._cmd_remove_categoria,
            "CRIA_PRODUTO": self._cmd_cria_produto,
            "LISTA_PRODUTOS": self._cmd_lista_produtos,
            "AUMENTA_STOCK_PRODUTO": self._cmd_aumenta_stock,
            "ATUALIZA_PRECO_PRODUTO": self._cmd_atualiza_preco,
            "CRIA_CLIENTE": self._cmd_cria_cliente,
            "LISTA_CLIENTES": self._cmd_lista_clientes,
            "ADICIONA_PRODUTO_CARRINHO": self._cmd_adiciona_produto_carrinho,
            "REMOVE_PRODUTO_CARRINHO": self._cmd_remove_produto_carrinho,
            "LISTA_CARRINHO": self._cmd_lista_carrinho,
            "CHECKOUT_CARRINHO": self._cmd_checkout,
            "LISTA_ENCOMENDAS": self._cmd_lista_encomenda,

            "EXIT": self._cmd_sai_aplicacao
            #TODO: restantes comandos
        }


    def _dividir_comando(self, comando): 
        try:
            partes = shlex.split(comando)
        except ValueError as e:
            raise ComandoMalFormado(comando)
        
        if len(partes) == 1:
            nome_comando = partes[0].upper()
            argumentos = []
            return nome_comando, argumentos
        elif len(partes) > 1: 
            nome_comando = partes[0].upper()
            argumentos = partes[1:]
            return nome_comando, argumentos
        else: 
            raise ComandoVazio()
    

    def _validar_n_args(self, args, n):
        if len(args) != n:
            raise NumeroArgumentosInvalido(n, len(args))

    def _obter_handler(self, nome):
        return self.HANDLERS[nome]

    def _cmd_cria_categoria(self, args, loja):
        self._validar_n_args(args, 1)
        nome_categoria = args[0]
        categoria = loja.criar_categoria(nome_categoria)
        return [20100, [categoria.obter_nome()]]

    def _cmd_lista_categoria(self, args, loja):
        self._validar_n_args(args, 0)

        categorias = loja.listar_categorias() #obtem dados da Loja (Lógica de Negócio)

        return [20200, [categorias]]


    def _cmd_remove_categoria(self,args, loja):
        self._validar_n_args(args, 1)
        nome_categoria = args[0]
        print(args)
        categoria_remover = loja.remover_categoria(nome_categoria) #obtem dados da Loja (Lógica de Negócio)
        return [20300, [categoria_remover]] #verificar depois

    def _cmd_cria_produto(self, args, loja):
        self._validar_n_args(args, 4)
        try:   
            preco = float(args[2]) 
        except ValueError:
            raise TipoArgumentoInvalido(args[2])
        try:
            quantidade = int(args[3])
        except ValueError:
            raise TipoArgumentoInvalido(args[3])

        nome_produto, nome_categoria, preco, quantidade = args[0], args[1], preco, quantidade
        cria_produto = loja.criar_produto(nome_produto, nome_categoria, preco, quantidade) #obtem dados da Loja (Lógica de Negócio)
        return [20400, [cria_produto]]
    
    def _cmd_lista_produtos(self, args, loja):
        self._validar_n_args(args, 0)
        produtos, quantidade_total_produtos = loja.listar_produtos() #obtem dados da Loja (Lógica de Negócio)

        return [20500, [produtos], quantidade_total_produtos] 
        
    def _cmd_aumenta_stock(self, args, loja):
        self._validar_n_args(args, 2)
        try:   
            delta_quantidade = int(args[1]) 
        except ValueError:
            raise TipoArgumentoInvalido(args[1])
        nome_produto , delta_quantidade = args[0], delta_quantidade

        produto = loja.aumentar_stock(nome_produto, delta_quantidade) #obtem dados da Loja (Lógica de Negócio)
        return [20600, [produto], delta_quantidade]

    def _cmd_atualiza_preco(self, args, loja):
        self._validar_n_args(args, 2)
        try:   
            novo_preco = float(args[1]) 
        except ValueError:
            raise TipoArgumentoInvalido(args[1])
        
        nome_produto, novo_preco = args[0], novo_preco
        produto = loja.atualizar_preco(nome_produto, novo_preco) #obtem dados da Loja (Lógica de Negócio)
        return [20700, [produto], novo_preco]
    
    def _cmd_cria_cliente(self, args,loja):
        self._validar_n_args(args, 3)
        cliente = loja.criar_cliente(args[0], args[1], args[2]) #cria um cliente na loja
        return [20800, [cliente]]

    def _cmd_lista_clientes(self, args, loja):
        self._validar_n_args(args, 0)
        clientes = loja.listar_clientes()
        return [20900, [clientes]]

    def _cmd_adiciona_produto_carrinho(self, args, loja):
        self._validar_n_args(args, 3)
        try: 
            id_cliente = int(args[0])
        except ValueError:
            raise TipoArgumentoInvalido(args[0])
        try:   
            quantidade = int(args[2]) 
        except ValueError:
            raise TipoArgumentoInvalido(args[2])
        
        nome = loja.adicionar_produto_carrinho(id_cliente, args[1], quantidade) #se receber o nome é porque a função concluiu com sucesso
        return [21000, [nome]]

    def _cmd_remove_produto_carrinho(self, args, loja):
        self._validar_n_args(args, 2)
        try:
            id_cliente = int(args[0])
        except:
            return TipoArgumentoInvalido(id_cliente)
        
        nome = loja.remover_produto_carrinho(id_cliente, args[1]) #se receber o nome é porque a função concluiu com sucesso
        return [21100, [nome]]

    def _cmd_lista_carrinho(self, args, loja):
        self._validar_n_args(args, 1)
        
        try:
            id_cliente = int(args[0])
        except ValueError:
            return TipoArgumentoInvalido(id_cliente)
        
        nr_total_produtos = loja.obter_quantidade_produtos_carrinho(id_cliente)

        if(nr_total_produtos == 0): #caso tenha 0 produtos no carrinho
            return "Carrinho vazio."
        
        nr_quantidade_total = loja.obter_quantidade_carrinho(id_cliente)
        carrinho = loja.lista_carrinho(id_cliente)
        preco_total = loja.obter_valor_total_carrinho(id_cliente)

        return [21200, [carrinho], nr_total_produtos, nr_quantidade_total, preco_total]

    def _cmd_checkout(self, args, loja):
        self._validar_n_args(args, 1)
        try:
            id_cliente = int(args[0])
        except ValueError:
            return TipoArgumentoInvalido(id_cliente)
        
        loja.checkout_carrinho_cliente(id_cliente)
        return [21300, []]

    def _cmd_lista_encomenda(self, args, loja):
        self._validar_n_args(args, 1)
       
        try:
            id_cliente = int(args[0])
        except ValueError:
            return TipoArgumentoInvalido(id_cliente)

        encomendas = loja.lista_encomenda(id_cliente)
        cliente = loja.obter_cliente_pelo_id(id_cliente)
        categorias_top = loja.categoria_top_encomendas_cliente(id_cliente)

        total_produtos = loja.total_produtos_encomendas_cliente(id_cliente)
        total_preco = loja.total_preco_encomendas_cliente(id_cliente)

        encomendas_ret = [] #lista das encomendas a retornar

        for e in encomendas:
            res = f"ID Encomenda: {e.obter_id()}\n"
            res += f"Data Encomenda: {e.obter_data().strftime('%Y-%m-%d %H:%M:%S')}\n"
            res += f"Total Produtos: {len(e.produtos_da_encomenda())}\n"
            res += f"Total Quantidade: {loja.quantidade_produtos_encomenda(e.obter_id())}\n"
            res += f"Total Preço: {e.total:.2f} euros\n"

            for p in e.produtos_da_encomenda():
                res += f"\n{p.obter_id()} - {p.obter_nome_produto()} ({p.obter_categoria()}, {p.obter_preco():.2f} euros, {p.obter_quantidade()} unidades);"

            if(len(encomendas) > 1 and e.obter_id() != encomendas[-1].obter_id()):
                res += "\n\n"

            encomendas_ret.append(res) #adiciona a entrada de uma encomenda à lista

        return [21400, [encomendas_ret], cliente, categorias_top, total_produtos, total_preco]

    def _cmd_sai_aplicacao(self, args):
        self._validar_n_args(args, 0)
        return "Saindo da aplicação do lado do servidor."
    
    def processar_comando(self, comando, loja):
        try:
            nome_comando, args = self._dividir_comando(comando)
            handler = self._obter_handler(nome_comando)
            resultado = handler(args, loja)
            return resultado
        except (ExcepcaoNegocio, ExcepcaoValidacao,ExcepcaoComando)  as e:
            return [e.code, e.dados]
        except Exception:
            erro = ErroInterno()
            return [erro.code, erro.dados]