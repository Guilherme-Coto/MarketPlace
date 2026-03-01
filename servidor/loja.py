from shared.utilities import normalizar_nome
from servidor.excepcoes import ExcepcaoSupermercadoCategoriaJaExistente
from servidor.categoria import Categoria


class Loja:

    def __init__(self):
        self._categorias = {}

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
    
    