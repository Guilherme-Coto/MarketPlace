from kazoo.client import KazooClient
import socket, pickle, struct, ssl

class Rede():
    def __init__(self, HOST_ZOOKEPER, ponto_acesso):
        self.ponto_acesso = ponto_acesso
        #SSL

        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
        self.context.verify_mode = ssl.CERT_NONE
        self.context.load_cert_chain(certfile='zookeper/serv.crt', keyfile='zookeper/serv.key')

        #Socket do servidor
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))
        self.sock.listen(0)

        #Configura o zookeper
        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.id = self.connect_zookeper()
        self.antecessor = None
        self.sucessor = None
        self.lista_compras = [] #isto é temporário é só para mostrar que espalha

        self.sslsock_ativo = None

    #Função que conecta ao zookeper
    def connect_zookeper(self):
        self.zk.start()

        #caso o nó /chain não exista cria-o
        if not self.no_existe("/chain"):
            self.create_no("/chain")

        ponto_acesso_bytes = pickle.dumps(self.ponto_acesso, protocol=pickle.HIGHEST_PROTOCOL)
        caminho = self.zk.create("/chain/server-",ponto_acesso_bytes,ephemeral=True, sequence=True)
        
        return int(caminho.split('-')[-1])
    

    def imprime_ip_sucessor(self):
        filhos = self.zk.get_children("/chain") #retorna o nome dos nós filhos
        for filho in filhos:
            print(filho)
            if self.sucessor == int(filho.split('-')[-1]):
                content = self.zk.get("/chain/"+filho)
                ponto_acesso_suc = pickle.loads(content[0])
                print(f"Sucessor\nIP: {ponto_acesso_suc.endereco_ip}\nPorto: {ponto_acesso_suc.porto}")
                

    def envia_mensagem(self, sslsock, mensagem):
        mensagem_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL)
        size_bytes = struct.pack('i',len(mensagem_bytes))
        sslsock.sendall(size_bytes + mensagem_bytes)
        #self.sock.sendall(size_bytes) #envia o tamanho da mensagem
        #self.sock.sendall(mensagem_bytes) #envia a mensagem toda

    def recebe_mensagem(self, sslsock):
        mensagem_tamanho = sslsock.recv(4)
        if not mensagem_tamanho: return None
        tamanho = struct.unpack('i', mensagem_tamanho)[0]

        mensagem_bytes = self.receive_all(sslsock, tamanho)
        return pickle.loads(mensagem_bytes)
    
    def receive_all(self, sock, tamanho):
        data = bytearray()
        while len(data) < tamanho:
            packet = sock.recv(tamanho - len(data))
            if not packet: return None
            data.extend(packet)
        return data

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

    #Função que define a função de watch
    def coloca_watch(self, caminho, func):
        self.zk.get_children(caminho, watch=func)

    def verifica_chain(self, event):
        print("A corrente foi modificada")
        self.set_after_before()
        self.coloca_watch(event.path, self.verifica_chain) #volta a colocar o watch
    
    #Esta função atualiza a head e a tail
    def set_after_before(self):
        self.antecessor = None
        self.sucessor = None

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

    #Função que retorna se este servidor é a head 
    def is_head(self):
        return self.antecessor == None
    
    #Função que retorna se este servidor é a tail
    def is_tail(self):
        return self.sucessor == None