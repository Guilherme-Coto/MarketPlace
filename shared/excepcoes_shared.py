# ---------------------------------------------
# Códigos de Operação (ver excepcoes abaixo)
# ---------------------------------------------

class OpCodes:

    def __init__(self):
        #Lista de Handlers de pedidos (são usados pelo cliente)
        # Esta lista tem (COMANDO, (PERMISSÕES))
        self.HANDLERS = {
            "CRIA_CATEGORIA": [self.CRIA_CATEGORIA, [3]],
            "LISTA_CATEGORIAS": [self.LISTA_CATEGORIAS, [0,1,2,3]],
            "REMOVE_CATEGORIA": [self.REMOVE_CATEGORIA, [3]],
            "CRIA_PRODUTO": [self.CRIA_PRODUTO, [2,3]],
            "LISTA_PRODUTOS": [self.LISTA_PRODUTOS, [0,1,2,3]],
            "AUMENTA_STOCK_PRODUTO": [self.AUMENTA_STOCK,[2,3]],
            "ATUALIZA_PRECO_PRODUTO": [self.ATUALIZA_PRECO,[2,3]],
            "CRIA_CLIENTE": [self.CRIA_CLIENTE,[0]],
            "LISTA_CLIENTES": [self.LISTA_CLIENTES,[2,3]],
            "ADICIONA_PRODUTO_CARRINHO": [self.ADICIONA_PRODUTO_CARRINHO,[1]],
            "REMOVE_PRODUTO_CARRINHO": [self.REMOVE_PRODUTO_CARRINHO,[1]],
            "LISTA_CARRINHO": [self.LISTA_CARRINHO,[1]],
            "CHECKOUT_CARRINHO": [self.CHECKOUT_CARRINHO,[1]],
            "LISTA_ENCOMENDAS": [self.LISTA_ENCOMENDAS,[1,2,3]],
            #"EXIT": self._cmd_sai_aplicacao
            
            #Códigos de Ok
            "OK_CRIA_CATEGORIA" : self.OK_CRIA_CATEGORIA,
            "OK_LISTA_CATEGORIAS" : self.OK_LISTA_CATEGORIAS,
            "OK_REMOVE_CATEGORIA" : self.OK_REMOVE_CATEGORIA,
            "OK_CRIA_PRODUTO" : self.OK_CRIA_PRODUTO,
            "OK_LISTA_PRODUTOS" : self.OK_LISTA_PRODUTOS,
            "OK_AUMENTA_STOCK" : self.OK_AUMENTA_STOCK,
            "OK_ATUALIZA_PRECO" : self.OK_ATUALIZA_PRECO,
            "OK_CRIA_CLIENTE" : self.OK_CRIA_CLIENTE,
            "OK_LISTA_CLIENTES" : self.OK_LISTA_CLIENTES,
            "OK_ADICIONA_CARRINHO" : self.OK_ADICIONA_CARRINHO,
            "OK_REMOVE_CARRINHO" : self.OK_REMOVE_CARRINHO,
            "OK_LISTA_CARRINHO" : self.OK_LISTA_CARRINHO,
            "OK_CHECKOUT" : self.OK_CHECKOUT,
            "OK_LISTA_ENCOMENDAS" : self.OK_LISTA_ENCOMENDAS,

            #Códigos de Erro de negócio
            "CATEGORIA_JA_EXISTE" : self.CATEGORIA_JA_EXISTE,
            "CATEGORIA_NAO_EXISTE" : self.CATEGORIA_NAO_EXISTE,
            "CATEGORIA_COM_PRODUTOS" : self.CATEGORIA_COM_PRODUTOS,
            "NOME_CATEGORIA_VAZIO": self.NOME_CATEGORIA_VAZIO,
            "NOME_CATEGORIA_INVALIDO": self.NOME_CATEGORIA_INVALIDO,
            "PRODUTO_JA_EXISTE" : self.PRODUTO_JA_EXISTE,
            "CATEGORIA_NAO_EXISTE_PRODUTO" : self.CATEGORIA_NAO_EXISTE_PRODUTO,
            "PRECO_INVALIDO" : self.PRECO_INVALIDO,
            "QUANTIDADE_INVALIDA" : self.QUANTIDADE_INVALIDA,
            "NOME_PRODUTO_INVALIDO" : self.NOME_PRODUTO_INVALIDO,
            "PRODUTO_NAO_EXISTE" : self.PRODUTO_NAO_EXISTE,
            "INCREMENTO_INVALIDO" : self.INCREMENTO_INVALIDO,
            "PRODUTO_NAO_EXISTE_PRECO" : self.PRODUTO_NAO_EXISTE_PRECO,
            "QUANTIDADE_INVALIDA_CARRINHO": self.QUANTIDADE_INVALIDA_CARRINHO,
            "STOCK_INSUFICIENTE": self.STOCK_INSUFICIENTE,
            "CLIENTE_NAO_EXISTE_REMOVE": self.CLIENTE_NAO_EXISTE_REMOVE,
            "PRODUTO_NAO_EXISTE_REMOVE": self.PRODUTO_NAO_EXISTE_REMOVE,
            "PRODUTO_NAO_NO_CARRINHO": self.PRODUTO_NAO_NO_CARRINHO,
            "CLIENTE_NAO_EXISTE_LISTA": self.CLIENTE_NAO_EXISTE_LISTA,
            "CLIENTE_NAO_EXISTE_CHECKOUT": self.CLIENTE_NAO_EXISTE_CHECKOUT,
            "CARRINHO_VAZIO": self.CARRINHO_VAZIO,
            "FALHA_ENCOMENDA": self.FALHA_ENCOMENDA,
            "CLIENTE_NAO_EXISTE_ENCOMENDAS": self.CLIENTE_NAO_EXISTE_ENCOMENDAS,
            "ERRO_GERAL_LISTA_ENCOMENDAS": self.ERRO_GERAL_LISTA_ENCOMENDAS,

            #Código erro genérico
            "ERRO_GENERICO": self.ERRO_GENERICO,
            "OP_CODE_INVALIDO": self.OP_CODE_INVALIDO,
            "MENSAGEM_MAL_FORMADA": self.MENSAGEM_MAL_FORMADA,
            "PEDIDO_NAO_E_LISTA": self.PEDIDO_NAO_E_LISTA,
            "PERFIL_INVALIDO": self.PERFIL_INVALIDO,
            "ID_UTILIZADOR_INVALIDO": self.ID_UTILIZADOR_INVALIDO,
            "SERILIZACAO_INVALIDA": self.SERILIZACAO_INVALIDA,
            "DESSERIALIZACAO_INVALIDA": self.DESSERIALIZACAO_INVALIDA,
            "TAMANHO_MENSAGEM_INVALIDO": self.TAMANHO_MENSAGEM_INVALIDO,
            "LIGACAO_INTERROMPIDA": self.LIGACAO_INTERROMPIDA,
            "TIMEOUT_COMUNICACAO": self.TIMEOUT_COMUNICACAO,
            "NUMERO_ARGUMENTOS_INVALIDO": self.NUMERO_ARGUMENTOS_INVALIDO,
            "TIPO_ARGUMENTO_INVALIDO": self.TIPO_ARGUMENTO_INVALIDO,
            "VALOR_ARGUMENTO_INVALIDO": self.VALOR_ARGUMENTO_INVALIDO,
            "ARGUMENTO_VAZIO": self.ARGUMENTO_VAZIO,
            "OPERACAO_NAO_AUTORIZADA": self.OPERACAO_NAO_AUTORIZADA,
            "UTILIZADOR_NAO_AUTENTICADO": self.UTILIZADOR_NAO_AUTENTICADO,
            "ERRO_INTERNO_SERVIDOR": self.ERRO_INTERNO_SERVIDOR
        }

    # -------------------------
    # PEDIDOS (1xxxx)
    # -------------------------
    CRIA_CATEGORIA = 10100
    LISTA_CATEGORIAS = 10200
    REMOVE_CATEGORIA = 10300

    CRIA_PRODUTO = 10400
    LISTA_PRODUTOS = 10500
    AUMENTA_STOCK = 10600
    ATUALIZA_PRECO = 10700

    CRIA_CLIENTE = 10800
    LISTA_CLIENTES = 10900

    ADICIONA_PRODUTO_CARRINHO = 11000
    REMOVE_PRODUTO_CARRINHO = 11100
    LISTA_CARRINHO = 11200
    CHECKOUT_CARRINHO = 11300

    LISTA_ENCOMENDAS = 11400

    # -------------------------
    # SUCESSO (2xxxx)
    # -------------------------
    OK_CRIA_CATEGORIA = 20100
    OK_LISTA_CATEGORIAS = 20200
    OK_REMOVE_CATEGORIA = 20300

    OK_CRIA_PRODUTO = 20400
    OK_LISTA_PRODUTOS = 20500
    OK_AUMENTA_STOCK = 20600
    OK_ATUALIZA_PRECO = 20700

    OK_CRIA_CLIENTE = 20800
    OK_LISTA_CLIENTES = 20900

    OK_ADICIONA_CARRINHO = 21000
    OK_REMOVE_CARRINHO = 21100
    OK_LISTA_CARRINHO = 21200
    OK_CHECKOUT = 21300

    OK_LISTA_ENCOMENDAS = 21400

    # -------------------------
    # ERROS GENÉRICOS (39xxx)
    # -------------------------
    ERRO_GENERICO = 39900
    OP_CODE_INVALIDO = 39901
    MENSAGEM_MAL_FORMADA = 39902
    PEDIDO_NAO_E_LISTA = 39903
    PERFIL_INVALIDO = 39906
    ID_UTILIZADOR_INVALIDO = 39907
    SERILIZACAO_INVALIDA = 39908
    DESSERIALIZACAO_INVALIDA = 39909
    TAMANHO_MENSAGEM_INVALIDO = 39910
    LIGACAO_INTERROMPIDA = 39912
    TIMEOUT_COMUNICACAO = 39913
    NUMERO_ARGUMENTOS_INVALIDO = 39914
    TIPO_ARGUMENTO_INVALIDO = 39915
    VALOR_ARGUMENTO_INVALIDO = 39916
    ARGUMENTO_VAZIO = 39918
    OPERACAO_NAO_AUTORIZADA = 39920
    UTILIZADOR_NAO_AUTENTICADO = 39921
    ERRO_INTERNO_SERVIDOR = 39928

    # -------------------------
    # ERROS DE NEGÓCIO (3xxxx)
    # -------------------------
    CATEGORIA_JA_EXISTE = 30110
    CATEGORIA_NAO_EXISTE = 30310
    CATEGORIA_COM_PRODUTOS = 30311
    NOME_CATEGORIA_VAZIO = 30112
    NOME_CATEGORIA_INVALIDO = 30111

    PRODUTO_JA_EXISTE = 30410
    CATEGORIA_NAO_EXISTE_PRODUTO = 30411
    PRECO_INVALIDO = 30412
    QUANTIDADE_INVALIDA = 30413
    NOME_PRODUTO_INVALIDO = 30414

    PRODUTO_NAO_EXISTE = 30610
    INCREMENTO_INVALIDO = 30611

    PRODUTO_NAO_EXISTE_PRECO = 30710
    NOVO_PRECO_INVALIDO = 30711

    EMAIL_JA_EXISTE = 30810
    NOME_CLIENTE_INVALIDO = 30811
    EMAIL_INVALIDO = 30812
    PASSWORD_INVALIDA = 30813

    CLIENTE_NAO_EXISTE = 31010
    PRODUTO_NAO_EXISTE_CARRINHO = 31011
    QUANTIDADE_INVALIDA_CARRINHO = 31012
    STOCK_INSUFICIENTE = 31013

    CLIENTE_NAO_EXISTE_REMOVE = 31110
    PRODUTO_NAO_EXISTE_REMOVE = 31111
    PRODUTO_NAO_NO_CARRINHO = 31112

    CLIENTE_NAO_EXISTE_LISTA = 31210

    CLIENTE_NAO_EXISTE_CHECKOUT = 31310
    CARRINHO_VAZIO = 31311
    FALHA_ENCOMENDA = 31312

    CLIENTE_NAO_EXISTE_ENCOMENDAS = 31410
    ERRO_GERAL_LISTA_ENCOMENDAS = 31401
    
    #-------------------------------------
    # Funções auxiliares
    #-------------------------------------

    def getComandoPorCodigo(self, codigo):
        for p, c in self.HANDLERS.items():
            if c == codigo:
                return p
            
    def getCodigoPorComando(self, comando):
        if self.HANDLERS[comando]:
            return self.HANDLERS[comando]

    def verificarPermissaoComando(self, comando, id_perfil):
        return id_perfil in self.HANDLERS[comando][1]

#--------------------------------------------------
#--------------------------------------------------
# Excepções Específicas (A LANÇAR NUNCA, SO EM ULTIMO CASO)
# APANHAR NO TRY CATCH
# -------------------------------------------------
#--------------------------------------------------

class ExcepcaoBase(Exception):
    def __init__(self, msg, code, dados=None):
        super().__init__(msg)
        self.msg = msg
        self.code = code
        self.dados = dados if dados is not None else []



class ExcepcaoComando(ExcepcaoBase):
    pass


class ExcepcaoValidacao(ExcepcaoBase):
    pass


class ExcepcaoNegocio(ExcepcaoBase):
    pass

class ExcepcaoInterna(ExcepcaoBase):
    pass

#--------------------------------------------------
#--------------------------------------------------
# Excepções Específicas (A LANÇAR ESPECIFICAMENTE)
# -------------------------------------------------
#--------------------------------------------------

# ----------------------------------
#   EXCEÇÕES DE COMANDO
# ----------------------------------

class ComandoDesconhecido(ExcepcaoComando):
    def __init__(self, nome):
        super().__init__(
            f"O comando {nome} não é conhecido.",
            OpCodes.OP_CODE_INVALIDO,
            [nome]
        )


class ComandoMalFormado(ExcepcaoComando):
    def __init__(self, comando):
        super().__init__(
            f"Não foi possível interpretar o comando '{comando}'.",
            OpCodes.MENSAGEM_MAL_FORMADA,
            [comando]
        )


class ComandoVazio(ExcepcaoComando):
    def __init__(self, *args):
        super().__init__(
            "Não é possível correr um comando vazio.",
            OpCodes.ARGUMENTO_VAZIO
        )


class NumeroArgumentosInvalido(ExcepcaoComando):
    def __init__(self, esperado, recebido):
        super().__init__(
            f"Número de argumentos inválido. Esperado {esperado}, recebido {recebido}.",
            OpCodes.NUMERO_ARGUMENTOS_INVALIDO,
            [esperado, recebido]
        )


# ----------------------------------
#   EXCEÇÕES DE VALIDAÇÃO
# ----------------------------------

class TipoArgumentoInvalido(ExcepcaoValidacao):
    def __init__(self, nome):
        super().__init__(
            f"O argumento '{nome}' tem tipo inválido.",
            OpCodes.TIPO_ARGUMENTO_INVALIDO,
            [nome]
        )

class NomeProdutoInvalido(ExcepcaoValidacao):
    def __init__(self, nome):
        super().__init__(
            f"O produto {nome} não é válido.",
            OpCodes.NOME_PRODUTO_INVALIDO,
            [nome]
        )

class NomeCategoriaVazio(ExcepcaoValidacao):
    def __init__(self, nome):
        super().__init__(
            f"A categoria {nome} não é válida, insira um nome.",
            OpCodes.NOME_CATEGORIA_VAZIO,
            [nome]
        )

class NomeCategoriaInvalido(ExcepcaoValidacao):
    def __init__(self, nome):
        super().__init__(
            f"O nome {nome} não é válido.",
            OpCodes.NOME_CATEGORIA_INVALIDO,
            [nome]
        )

class ValorArgumentoInvalido(ExcepcaoValidacao):
    def __init__(self, msg="Valor inválido.", *args):
        super().__init__(msg, OpCodes.VALOR_ARGUMENTO_INVALIDO)


class PrecoInvalido(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Preço inválido. Deve ser maior que zero.",
            OpCodes.PRECO_INVALIDO
        )


class QuantidadeInvalida(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Quantidade inválida.",
            OpCodes.QUANTIDADE_INVALIDA
        )


class QuantidadeCarrinhoInvalida(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Quantidade inválida no carrinho.",
            OpCodes.QUANTIDADE_INVALIDA_CARRINHO
        )


class EmailInvalido(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Email inválido.",
            OpCodes.EMAIL_INVALIDO
        )


class PasswordInvalida(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Password inválida.",
            OpCodes.PASSWORD_INVALIDA
        )

class ValorIncrementoInvalido(ExcepcaoValidacao):
    def __init__(self, quantidade):
        super().__init__(
            f"O valor {quantidade} de incremento é inválido.",
            OpCodes.INCREMENTO_INVALIDO,
            [quantidade]
        )

class NomeClienteInvalido(ExcepcaoValidacao):
    def __init__(self, *args):
        super().__init__(
            "Nome de cliente inválido.",
            OpCodes.NOME_CLIENTE_INVALIDO
        )

# ----------------------------------
#   EXCEÇÕES DE NEGÓCIO
# ----------------------------------

class CategoriaJaExiste(ExcepcaoNegocio):
    def __init__(self, nome):
        super().__init__(
            f"A categoria {nome} já existe.",
            OpCodes.CATEGORIA_JA_EXISTE,
            [nome]
        )


class CategoriaNaoExiste(ExcepcaoNegocio):
    def __init__(self, nome):
        super().__init__(
            f"A categoria {nome} não existe.",
            OpCodes.CATEGORIA_NAO_EXISTE,
            [nome]
        )


class CategoriaComProdutos(ExcepcaoNegocio):
    def __init__(self, nome):
        super().__init__(
            f"A categoria {nome} tem produtos associados.",
            OpCodes.CATEGORIA_COM_PRODUTOS,
            [nome]
        )


class ProdutoJaExiste(ExcepcaoNegocio):
    def __init__(self, nome):
        super().__init__(
            f"O produto {nome} já existe.",
            OpCodes.PRODUTO_JA_EXISTE,
            [nome]
        )


class ProdutoNaoExiste(ExcepcaoNegocio):
    def __init__(self, nome=""):
        super().__init__(
            f"O produto {nome} não existe." if nome else "Produto não existe.",
            OpCodes.PRODUTO_NAO_EXISTE,
            [nome]
        )


class ClienteNaoExiste(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Cliente não existe.",
            OpCodes.CLIENTE_NAO_EXISTE
        )


class EmailJaExiste(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Email já registado.",
            OpCodes.EMAIL_JA_EXISTE
        )


class StockInsuficiente(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Stock insuficiente.",
            OpCodes.STOCK_INSUFICIENTE
        )


class ProdutoNaoNoCarrinho(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Produto não está no carrinho.",
            OpCodes.PRODUTO_NAO_NO_CARRINHO
        )


class CarrinhoVazio(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Carrinho vazio.",
            OpCodes.CARRINHO_VAZIO
        )


class FalhaEncomenda(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Falha ao criar encomenda.",
            OpCodes.FALHA_ENCOMENDA
        )

class ErroGeralListarEncomendas(ExcepcaoNegocio):
    def __init__(self, *args):
        super().__init__(
            "Falha ao listar encomendas",
            OpCodes.ERRO_GERAL_LISTA_ENCOMENDAS
        )


# ----------------------------------
#   EXCEÇÕES INTERNAS
# ----------------------------------

class ErroInterno(ExcepcaoInterna):
    def __init__(self, msg="Erro interno do servidor.", *args):
        super().__init__(msg, OpCodes.ERRO_INTERNO_SERVIDOR)


class OperacaoNaoAutorizada(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Operação não autorizada.",
            OpCodes.OPERACAO_NAO_AUTORIZADA
        )


class UtilizadorNaoAutenticado(ExcepcaoInterna):
    def __init__(self,*args):
        super().__init__(
            "Utilizador não autenticado.",
            OpCodes.UTILIZADOR_NAO_AUTENTICADO
        )
    
class LigacaoInterrompida(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Ligação interrompida inesperadamente.",
            OpCodes.LIGACAO_INTERROMPIDA
        )
    
class TamanhoMensagemInvalido(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Tamanho da mensagem inválido.",
            OpCodes.TAMANHO_MENSAGEM_INVALID
        )

class SerilizacaoInvalida(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Serilização de dados inválida",
            OpCodes.SERILIZACAO_INVALIDA
        )

class DesserializacaoInvalida(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Desserialização de dados recebidos inválida",
            OpCodes.DESSERIALIZACAO_INVALIDA
        )

class PerfilInvalido(ExcepcaoInterna):
    def __init__(self, id_perfil):
        super().__init__(
            f"O id {id_perfil} de perfil não é válido.",
            OpCodes.PERFIL_INVALIDO,
            [id_perfil]
        )

class UtilizadorInvalido(ExcepcaoInterna):
    def __init__(self, id_utilizador):
        print(id_utilizador)
        super().__init__(
            f"O id {id_utilizador} não consta nos registos dos nossos clientes.",
            OpCodes.ID_UTILIZADOR_INVALIDO,
            [id_utilizador]
        )

class TimeoutComunicacao(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Tempo de execução excedido",
            OpCodes.TIMEOUT_COMUNICACAO
        )

class PedidoNaoELista(ExcepcaoInterna):
    def __init__(self, *args):
        super().__init__(
            "Objeto recebido não é uma lista",
            OpCodes.PEDIDO_NAO_E_LISTA
        )