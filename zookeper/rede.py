from kazoo.client import KazooClient

class Rede():
    def __init__(self, HOST_ZOOKEPER):
        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
    
    #Função que conecta ao zookeper
    def connect_zookeper(self):
        self.zk.start()

    #Função que verifica se o nó existe
    def no_existe(self, caminho):
        return self.zk.exists(caminho) is not None

    #Função que cria um nó
    def create_no(self, caminho):
        self.zk.create(caminho)

    #Função que cria um nó sequencial dentro da chain
    def create_no_sequencial(self, caminho):
        self.zk.create("/chain" + caminho, ephemeral=True, sequence=True)

    #Função que define o contéudo de um nó
    def conteudo_no(self, caminho, conteudo):
        self.zk.set(caminho, conteudo.encode())

    def coloca_watch(self, caminho, func):
        self.zk.get_children(caminho, watch=func)

    def verifica_chain(self, event):
        print("A corrente foi modificada")
        self.coloca_watch(event.path, self.verifica_chain) #volta a colocar o watch