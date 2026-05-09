from kazoo.client import KazooClient

class Rede():
    def __init__(self, HOST_ZOOKEPER):
        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.id = self.connect_zookeper()
        self.antecessor = None
        self.sucessor = None
    
    #Função que conecta ao zookeper
    def connect_zookeper(self):
        self.zk.start()

        #caso o nó /chain não exista cria-o
        if not self.no_existe("/chain"):
            self.create_no("/chain")

        caminho = self.zk.create("/chain/server-", ephemeral=True, sequence=True)
        return int(caminho.split('-')[-1])

    #Função que verifica se o nó existe
    def no_existe(self, caminho):
        return self.zk.exists(caminho) is not None

    #Função que cria um nó
    def create_no(self, caminho):
        self.zk.create(caminho)

    #Função que cria um nó sequencial dentro da chain
    def create_no_sequencial(self, caminho):
        return caminho

    #Função que define o contéudo de um nó
    def conteudo_no(self, caminho, conteudo):
        self.zk.set(caminho, conteudo.encode())

    def coloca_watch(self, caminho, func):
        self.zk.get_children(caminho, watch=func)

    def verifica_chain(self, event):
        print("A corrente foi modificada")
        self.set_after_before()
        self.coloca_watch(event.path, self.verifica_chain) #volta a colocar o watch
    
    #Esta função atualiza a head e a tail
    def set_after_before(self):
        filhos = self.zk.get_children("/chain") #retorna o nome dos nós filhos

        #procura o antecessor
        for filho in filhos:
            id_verify = int(filho.split('-')[-1])

            if id_verify < self.id: #verifica o antecessor
                if self.antecessor == None:
                    self.antecessor = id_verify #define o antecessor
                else:
                    if id_verify > self.antecessor:
                        self.antecessor = id_verify

            if id_verify > self.id:
                if self.sucessor == None:
                    self.sucessor = id_verify #define o sucessor
                else:
                    if id_verify < self.sucessor:
                        self.sucessor = id_verify

        # Como encontrar a head e a tail !
        #
        #filhos = self.zk.get_children("/chain") #retorna o nome dos nós filhos
        #self.head = int(filhos[0].split('-')[-1])
        #self.tail = int(filhos[-1].split('-')[-1])

    def disconect(self):
        self.zk.stop()
        self.zk.close()