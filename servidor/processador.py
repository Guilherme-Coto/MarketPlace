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
        return f"Categoria {categoria.obter_nome()} criada com sucesso."

    def _cmd_lista_categoria(self, args):
        self._validar_n_args(args, 0)

        categorias = self.loja.listar_categorias() #obtem dados da Loja (Lógica de Negócio)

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


    def _cmd_remove_categoria(self,args):
        self._validar_n_args(args, 1)
        nome_categoria = args[0]
        categoria_remover = self.loja.remover_categoria(nome_categoria) #obtem dados da Loja (Lógica de Negócio)
        return f"Categoria {categoria_remover} removida com sucesso."

    def _cmd_cria_produto(self, args):
        self._validar_n_args(args, 4)
        nome_produto, nome_categoria, preco, quantidade = args[0], args[1], float(args[2]), int(args[3])
        cria_produto = self.loja.criar_produto(nome_produto, nome_categoria, preco, quantidade) #obtem dados da Loja (Lógica de Negócio)
        return f"Produto {cria_produto} criado com sucesso."

    def _cmd_lista_produtos(self, args):
        self._validar_n_args(args, 0)
        produtos, quantidade_total_produtos = self.loja.listar_produtos() #obtem dados da Loja (Lógica de Negócio)

        nr_total_produtos = len(produtos) #a partir do tamnaho da lista dos produtos obtem-se o numero total dos produtos

        if nr_total_produtos == 0: #caso não haja produtos na loja
            res = "Sem Produtos"
        else:
            res = f"\nTotal Produtos: {nr_total_produtos}\nTotal Quantidade: {quantidade_total_produtos}\n"
            for p in produtos:
                res2 = f"\n{p.obter_id()} - {p.obter_nome_produto()} ({p.obter_categoria()}, {p.obter_preco():.2f} euros, {p.obter_quantidade()} unidades);" #para cada produto chama-se os métodos da classe que se deseja
                res += res2
        return res

    def _cmd_aumenta_stock(self, args):
        self._validar_n_args(args, 2)
        nome_produto , delta_quantidade= args[0], int(args[1])
        produto = self.loja.aumentar_stock(nome_produto, delta_quantidade) #obtem dados da Loja (Lógica de Negócio)
        return f"Stock do produto {produto} aumentado em {delta_quantidade} unidades com sucesso."

    def _cmd_atualiza_preco(self, args):
        self._validar_n_args(args, 2)
        nome_produto, novo_preco= args[0], float(args[1])
        produto = self.loja.atualizar_preco(nome_produto, novo_preco) #obtem dados da Loja (Lógica de Negócio)
        return f"O preco do produto {produto} foi atualizado para {novo_preco} com sucesso."

    def _cmd_cria_cliente(self, args):
        self._validar_n_args(args, 3)
        cliente = self.loja.criar_cliente(args[0], args[1], args[2]) #cria um cliente na loja
        return f"Cliente criado com sucesso com identificador único {cliente.obter_id()}"

    def _cmd_lista_clientes(self, args):
        self._validar_n_args(args, 0)

        clientes = self.loja.listar_clientes()

        nr_clientes = len(clientes)
        if nr_clientes == 0:
            res = "Sem Clientes" #caso a loja retorne 0 clientes
        else:
            res = f"Total Clientes: {nr_clientes}\n"
            for c in clientes:
                res += f"\n{c.obter_id()} - {c.obter_nome_cliente()} ({c.obter_email()});"
        return res

    def _cmd_adiciona_produto_carrinho(self, args):
        self._validar_n_args(args, 3)
        nome = self.loja.adicionar_produto_carrinho(args[0], args[1], int(args[2])) #se receber o nome é porque a função concluiu com sucesso
        return f"Produto {nome} adicionado com sucesso ao carrinho."

    def _cmd_remove_produto_carrinho(self, args):
        self._validar_n_args(args, 2)
        nome = self.loja.remover_produto_carrinho(args[0], args[1]) #se receber o nome é porque a função concluiu com sucesso
        return f"Produto {nome} removido com sucesso do carrinho de compras."

    def _cmd_lista_carrinho(self, args):
        self._validar_n_args(args, 1)
        nr_total_produtos = self.loja.obter_quantidade_produtos_carrinho(int(args[0]))

        if(nr_total_produtos == 0): #caso tenha 0 produtos no carrinho
            return "Carrinho vazio."
        
        nr_quantidade_total = self.loja.obter_quantidade_carrinho(int(args[0]))
        carrinho = self.loja.lista_carrinho(int(args[0]))
        preco_total = self.loja.obter_valor_total_carrinho(int(args[0]))

        res = f"Total Produtos: {nr_total_produtos}\nTotal Quantidade; {nr_quantidade_total}\nTotal Preço: {preco_total:.2f} euros\n"

        for entrada in carrinho:
            res += "\n" + entrada
    
        return res

    def _cmd_checkout(self, args):
        self._validar_n_args(args, 1)
        self.loja.checkout_carrinho_cliente(int(args[0]))
        return "Checkout de carrinho de compras efetuado com sucesso. Encomenda criada com sucesso a partir do carrinho."

    def _cmd_lista_encomenda(self, args):
        self._validar_n_args(args, 1)
        encomendas = self.loja.lista_encomenda(int(args[0]))
        cliente = self.loja.obter_cliente_pelo_id(int(args[0]))
        categorias_top = self.loja.categoria_top_encomendas_cliente(int(args[0]))

        
        res = f"\nCliente: {cliente.obter_nome_cliente()} {cliente.obter_email()}\n"
        res += f"Total Encomendas: {len(encomendas)}\n"
        res += f"Total Produtos: {self.loja.total_produtos_encomendas_cliente(int(args[0]))}\n"
        res += f"Total Preço: {self.loja.total_preco_encomendas_cliente(int(args[0]))}\n"
    
        #as encomendas vão ter pelo menos uma categoria top
        res += f"Categoria Top: {categorias_top[0]}"

        #caso hajam mais, vão ser listas
        if(len(categorias_top) > 1):
            for ct in categorias_top[1:]:
                res += f", {ct}"

        res += "\n\n"

        for e in encomendas:
            res += f"ID Encomenda: {e.obter_id()}\n"
            res += f"Data Encomenda: {e.obter_data().strftime('%Y-%m-%d %H:%M:%S')}\n"
            res += f"Total Produtos: {len(e.produtos_da_encomenda())}\n"
            res += f"Total Quantidade: {self.loja.quantidade_produtos_encomenda(e.obter_id())}\n"
            res += f"Total Preço: {e.total:.2f} euros\n"

            for p in e.produtos_da_encomenda():
                res += f"\n{p.obter_id()} - {p.obter_nome_produto()} ({p.obter_categoria()}, {p.obter_preco():.2f} euros, {p.obter_quantidade()} unidades);"

            if(len(encomendas) > 1 and e.obter_id() != encomendas[-1].obter_id()):
                res += "\n\n"

        return res

    def _cmd_sai_aplicacao(self, args):
        self._validar_n_args(args, 0)
        return "Saindo da aplicação do lado do servidor."
    
    def processar_comando(self, comando):
        try:
            nome_comando, args = self._dividir_comando(comando)
            handler = self._obter_handler(nome_comando)
        
            resultado = handler(args)
            return f"OK; {resultado}"
        except (ExcepcaoSupermercado, ExcepcaoComandoInvalido) as e:
            return f"NOK; {e}"
