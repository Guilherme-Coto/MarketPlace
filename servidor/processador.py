#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from servidor.excepcoes import ExcepcaoComandoInvalido
from servidor.excepcoes import ExcepcaoComandoDesconhecido
from servidor.excepcoes import ExcepcaoComandoNumeroArgumentosIncorreto
from servidor.excepcoes import ExcepcaoSupermercado
from servidor.excepcoes import ExcepcaoComandoNaoInterpretavel
from servidor.excepcoes import ExcepcaoComandoVazio
import shlex
from servidor.loja import Loja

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

    def reset(self): 
        Loja.reset()

    def __init__(self):
        self.loja = Loja()
        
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
            raise ExcepcaoComandoNaoInterpretavel(comando)
        
        if len(partes) == 1:
            nome_comando = partes[0].upper()
            argumentos = []
            return nome_comando, argumentos
        elif len(partes) > 1: 
            nome_comando = partes[0].upper()
            argumentos = partes[1:]
            return nome_comando, argumentos
        else: 
            raise ExcepcaoComandoVazio()
    

    def _validar_n_args(self, args, n):
        if len(args) != n:
            raise ExcepcaoComandoNumeroArgumentosIncorreto(n, len(args))

    def _obter_handler(self, nome):
        try:
            comando = self.HANDLERS[nome] 
        except KeyError:
            raise ExcepcaoComandoDesconhecido(nome)
        return comando

    def _cmd_cria_categoria(self, args):
        self._validar_n_args(args, 1)
        nome_categoria = args[0]
        categoria = self.loja.criar_categoria(nome_categoria)
        return [20100, [categoria.obter_nome()]]

    def _cmd_lista_categoria(self, args):
        self._validar_n_args(args, 0)

        categorias = self.loja.listar_categorias() #obtem dados da Loja (Lógica de Negócio)

        return [20200, [categorias]]


    def _cmd_remove_categoria(self,args):
        self._validar_n_args(args, 1)
        nome_categoria = args[0]
        print(args)
        categoria_remover = self.loja.remover_categoria(nome_categoria) #obtem dados da Loja (Lógica de Negócio)
        return [20300, [categoria_remover]] #verificar depois

    def _cmd_cria_produto(self, args):
        self._validar_n_args(args, 4)
        nome_produto, nome_categoria, preco, quantidade = args[0], args[1], float(args[2]), int(args[3])
        cria_produto = self.loja.criar_produto(nome_produto, nome_categoria, preco, quantidade) #obtem dados da Loja (Lógica de Negócio)
        return [20400, [cria_produto]]
    
    def _cmd_lista_produtos(self, args):
        self._validar_n_args(args, 0)
        produtos, quantidade_total_produtos = self.loja.listar_produtos() #obtem dados da Loja (Lógica de Negócio)

        return [20500, [produtos], quantidade_total_produtos] 
        
    def _cmd_aumenta_stock(self, args):
        self._validar_n_args(args, 2)
        nome_produto , delta_quantidade= args[0], int(args[1])
        produto = self.loja.aumentar_stock(nome_produto, delta_quantidade) #obtem dados da Loja (Lógica de Negócio)
        
        return [20600, [produto], delta_quantidade]

    def _cmd_atualiza_preco(self, args):
        self._validar_n_args(args, 2)
        nome_produto, novo_preco= args[0], float(args[1])
        produto = self.loja.atualizar_preco(nome_produto, novo_preco) #obtem dados da Loja (Lógica de Negócio)
        return [20700, [produto], novo_preco]
    
    def _cmd_cria_cliente(self, args):
        self._validar_n_args(args, 3)
        cliente = self.loja.criar_cliente(args[0], args[1], args[2]) #cria um cliente na loja
        return [20800, [cliente]]

    def _cmd_lista_clientes(self, args):
        self._validar_n_args(args, 0)
        clientes = self.loja.listar_clientes()
        return [20900, [clientes]]

    def _cmd_adiciona_produto_carrinho(self, args):
        self._validar_n_args(args, 3)
        nome = self.loja.adicionar_produto_carrinho(args[0], args[1], int(args[2])) #se receber o nome é porque a função concluiu com sucesso
        return [21000, [nome]]

    def _cmd_remove_produto_carrinho(self, args):
        self._validar_n_args(args, 2)
        nome = self.loja.remover_produto_carrinho(args[0], args[1]) #se receber o nome é porque a função concluiu com sucesso
        return [21100, [nome]]

    def _cmd_lista_carrinho(self, args):
        self._validar_n_args(args, 1)
        nr_total_produtos = self.loja.obter_quantidade_produtos_carrinho(int(args[0]))

        nr_quantidade_total = self.loja.obter_quantidade_carrinho(int(args[0]))
        carrinho = self.loja.lista_carrinho(int(args[0]))
        preco_total = self.loja.obter_valor_total_carrinho(int(args[0]))

        return [21200, [carrinho], nr_total_produtos, nr_quantidade_total, preco_total]

    def _cmd_checkout(self, args):
        self._validar_n_args(args, 1)
        self.loja.checkout_carrinho_cliente(int(args[0]))
        return [21300, []]

    def _cmd_lista_encomenda(self, args):
        self._validar_n_args(args, 1)
        encomendas = self.loja.lista_encomenda(int(args[0]))
        cliente = self.loja.obter_cliente_pelo_id(int(args[0]))
        categorias_top = self.loja.categoria_top_encomendas_cliente(int(args[0]))

        total_produtos = self.loja.total_produtos_encomendas_cliente(int(args[0]))
        total_preco = self.loja.total_preco_encomendas_cliente(int(args[0]))
    
        encomendas_ret = [] #lista das encomendas a retornar

        for e in encomendas:
            res = f"ID Encomenda: {e.obter_id()}\n"
            res += f"Data Encomenda: {e.obter_data().strftime('%Y-%m-%d %H:%M:%S')}\n"
            res += f"Total Produtos: {len(e.produtos_da_encomenda())}\n"
            res += f"Total Quantidade: {self.loja.quantidade_produtos_encomenda(e.obter_id())}\n"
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
    
    def processar_comando(self, comando):
        try:
            nome_comando, args = self._dividir_comando(comando)
            handler = self._obter_handler(nome_comando)
        
            resultado = handler(args)
            return resultado
        except (ExcepcaoSupermercado, ExcepcaoComandoInvalido) as e:
            return f"NOK; {e}"
