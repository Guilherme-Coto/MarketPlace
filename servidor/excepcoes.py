#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

# -----------------------------------
#   Excepções de Comando inválido
# -----------------------------------

class ExcepcaoComandoInvalido(Exception):

    def __init__(self, msg):
        super().__init__(msg)

class ExcepcaoArgumentoFloatInvalido(ExcepcaoComandoInvalido):

    def __init__(self, nome_argumento):
        super().__init__(f"O argumento \'{nome_argumento}'\ não é um float válido.")    
class ExcepcaoArgumentoNaoInteiro(ExcepcaoComandoInvalido):

    def __init__(self, nome_argumento):
        super().__init__(f"O argumento \'{nome_argumento}'\ não é um inteiro válido.")    

class ExcepcaoComandoNaoInterpretavel(ExcepcaoComandoInvalido):

    def __init__(self, comando):
        super().__init__(f"Não foi possível interpretar o comando \'{comando}\'. ")

class ExcepcaoComandoVazio(ExcepcaoComandoInvalido):

    def __init__(self):
        super().__init__(f"Não é possível correr um comando vazio. ")

class ExcepcaoComandoDesconhecido(ExcepcaoComandoInvalido):

    def __init__(self, nome_comando):
        super().__init__(f"O comando {nome_comando} não é conhecido. ")

class ExcepcaoComandoNumeroArgumentosIncorreto(ExcepcaoComandoInvalido):

    def __init__(self, nr_argumentos_esperado, nr_argumentos_fornecido):
        super().__init__(f"O número de argumentos é inválido. O esperado é {nr_argumentos_esperado} e não {nr_argumentos_fornecido}. ")


# ----------------------------------
#   Excepções de Regras de Negócio
# ----------------------------------
class ExcepcaoSupermercado(Exception):
    
    def __init__(self, msg):
        super().__init__(msg)

class ExcepcaoSupermercadoCategoriaJaExistente(ExcepcaoSupermercado):

    def __init__(self, nome_categoria):
        super().__init__(f"A categoria {nome_categoria} já existe. ")


#usado para o comando remover categoria
class ExcepcaoSupermercadoCategoriaComStock(ExcepcaoSupermercado):
    def __init__(self, nome_categoria):
        super().__init__(f"A categoria {nome_categoria} contém produtos com quantidade disponível superior a zero.")

class ExcepcaoSupermercadoCategoriaNaoExistente(ExcepcaoSupermercado):
    def __init__(self, nome_categoria):
        super().__init__(f"A categoria {nome_categoria} não existe.")

#usados produto
class ExcepcaoSupermercadoProdutoJaExistente(ExcepcaoSupermercado):
    def __init__(self, nome_produto):
        super().__init__(f"O produto {nome_produto} já existe.")

class ExcepcaoSupermercadoProdutoNaoExistente(ExcepcaoSupermercado):
    def __init__(self, nome_produto):
        super().__init__(f"O produto {nome_produto} não existe.")

class ExcepcaoSupermercadoPrecoInvalido(ExcepcaoSupermercado):
    def __init__(self, preco):
        super().__init__(f"O preco {preco} tem de ser um valor númerico positivo e superior a zero.")

class ExcepcaoSupermercadoStockInvalido(ExcepcaoSupermercado):
    def __init__(self, quantidade):
        super().__init__(f"A quantidade {quantidade} tem de ser um valor númerico inteiro maior ou igual a zero.")

#usado no adicionar produto ao carrinho dum cliente
class ExcepcaoSupermercadoStockDisponivelInvalido(ExcepcaoSupermercado):
    def __init__(self, quantidade):
        super().__init__(f"A quantidade {quantidade} que pediu não está disponível.")

class ExcepcaoSupermercadoProdutoNaoExiste(ExcepcaoSupermercado):
    def __init__(self, nome):
        super().__init__(f"O produto {nome} não existe.")

#exceção do cliente que não exista 
class ExcepcaoSupermercadoClienteNaoExiste(ExcepcaoSupermercado):
    def __init__(self, id):
        super().__init__(f"O cliente com o id {id} não existe.")

class ExcepcaoSupermercadoProdutoNaoEncontrado(ExcepcaoSupermercado):
    def __init__(self, nome):
        super().__init__(f"O produto {nome} não está no carrinnho.")

#exceção do carrinho vazio
class ExcepcaoSupermercadoCarrinhoVazio(ExcepcaoSupermercado):
    def __init__(self, id):
        super().__init__(f"O carrinho do cliente com o id {id} está vazio.")
