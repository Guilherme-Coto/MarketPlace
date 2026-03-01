from shared.utilities import normalizar_nome
from servidor.excepcoes import ExcepcaoSupermercadoCategoriaJaExistente
from servidor.excepcoes import ExcepcaoSupermercado
from servidor.categoria import Categoria
from servidor.cliente import Cliente

class Loja:

    def __init__(self):
        self._categorias = {}
        self._clientes = {}

    def reset(): 
        Categoria._contador_global = 1
        # TODO: MUITO IMPORTANTE Completar esta funcao para Testes Unitários puderem executar sem problemas

    # -----------------------------
    # Categorias
    # -----------------------------
    def criar_categoria(self, nome):
        nome = normalizar_nome(nome)
        if self.obter_id_categoria(nome) is not None:
            raise ExcepcaoSupermercadoCategoriaJaExistente(nome)
        categoria = Categoria(nome)
        self._categorias[categoria.id] = categoria
        return categoria
    
    def obter_id_categoria(self, nome): 
        for c in self._categorias.values(): 
            if nome == c.nome: 
                return c.id
        return None

    def listar_categorias(self):
        ordem_id_categoria = []
        for c in self._categorias.values():
            ordem_id_categoria.append(c.id)

        ordem_id_categoria.sort()
        categorias_ordenadas = []
        for id in ordem_id_categoria:
            categorias_ordenadas.append(self._categorias[id])

        return categorias_ordenadas
    
    #------------------------------
    # Clientes
    #------------------------------
    def criar_cliente(self, nome, email, password):
        if self.obter_id_cliente(email) is not None:
            #verificar esta linha depois se é preciso implementar a exceção nova ou usar esta com a mensagem
            raise ExcepcaoSupermercado("O email do cliente já existe.")

        cliente = Cliente(nome.strip(), email, password) #verificar depois o nome redudante
        self._clientes[cliente.id] = cliente    
        return cliente

    def obter_id_cliente(self, email):
        for c in self._clientes.values():
            if c.email.lower() == email.lower():
                return c.id
        return None
    
    def listar_clientes(self):
        ordem_id_clientes = []
        for c in self._clientes.values():
            ordem_id_clientes.append(c.id)
        
        ordem_id_clientes.sort()
        clientes_ordenados = []
        for id in ordem_id_clientes:
            clientes_ordenados.append(self._clientes[id])

        return clientes_ordenados