#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket
import struct
import ssl
import pickle #perguntar ao stor se posso ter aqui o pickle !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
from shared.socket_utilities import PontoAcesso
from servidor.processador import Processador
from kazoo.client import KazooClient


class TCPSocketServidor:
    """
    Camada Transporte:
    - não interpreta comandos
    - não chama Loja
    - não faz validações de negócio
    - só move strings
    """

    def __init__(self, ponto_acesso, HOST_ZOOKEPER):
        self.ponto_acesso = ponto_acesso
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))
        self.sock.listen(0)

        #SSL
        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
        self.context.verify_mode = ssl.CERT_NONE
        self.context.load_cert_chain(certfile='servidor/serv.crt', keyfile='servidor/serv.key')

        #Configura o zookeper
        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.id = self.connect_zookeper()
        self.antecessor = None
        self.sucessor = None

        self.sslsock_ativo = None

    def adicionar_cliente(self):
        (conn_sock, (addr, port)) = self.sock.accept()
        print('SERVIDOR> Servidor ligado a %s no porto %s' % (addr, port))
        return conn_sock

    def recebe_comando(self, cliente):
        mensagem_tamanho = cliente.recv(4) #recebe um inteiro com o tamanho a ler

        #garante que recebe uma mensagem com inteiro
        if not mensagem_tamanho or len(mensagem_tamanho) < 4:
            return None
        
        tamanho = struct.unpack('i', mensagem_tamanho)[0] #dá unpack
        mensagem_bytes = self.receive_all(cliente, tamanho) #vai ler a mensagem toda

        return mensagem_bytes

    def enviar_resposta(self, cliente, size_bytes, mensagem):
        cliente.sendall(size_bytes)
        cliente.sendall(mensagem)

    def close_socket(self):
        self.sock.close()

    #Função responsável por receber os dados todos
    def receive_all(self, cliente, tamanho):
        mensagem_bytes = b''

        #percorre enquanto o tamanho da mensagem for menor que o esperado
        while len(mensagem_bytes) < tamanho:        
            mensagem_bytes += cliente.recv(tamanho - len(mensagem_bytes))

        return mensagem_bytes
    
    #Funções do zookeper e novas
    
    #Função que cria um nó
    def create_no(self, caminho):
        self.zk.create(caminho)

    #Função que conecta ao zookeper
    def connect_zookeper(self):
        self.zk.start()

        #caso o nó /chain não exista cria-o
        if not self.no_existe("/chain"):
            self.create_no("/chain")

        ponto_acesso_bytes = pickle.dumps(self.ponto_acesso, protocol=pickle.HIGHEST_PROTOCOL)
        caminho = self.zk.create("/chain/server-",ponto_acesso_bytes,ephemeral=True, sequence=True)
        
        return int(caminho.split('-')[-1])

    #Função que define a função de watch
    def coloca_watch(self, caminho):
        self.zk.get_children(caminho, self.verifica_chain)

    def verifica_chain(self, event):
        print("A corrente foi modificada")
        self.set_after_before()
        self.coloca_watch("/chain") #volta a colocar o watch
    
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


        #vai buscar o ip do antecessor
        if self.antecessor is not None:
            caminho = f"/chain/server-{str(self.antecessor).zfill(10)}"
            data_antecessor, _ = self.zk.get(caminho)
            ip_antecessor = pickle.loads(data_antecessor)

        #vai buscar o ip do sucessor
        if self.sucessor is not None:
            caminho = f"/chain/server-{str(self.sucessor).zfill(10)}"
            data_sucessor, _ = self.zk.get(caminho)
            ip_sucessor = pickle.loads(data_sucessor)

        #se não for a head
        #if self.antecessor != None: 
            #print("Não sou a head!")
            #self.sock.close()
            #self.sock.bind((ip_antecessor.endereco_ip, int(ip_antecessor.ponto_acesso.porto)))
            #self.sock.listen(0)
            #self.propaga_loja()

    #Função que verifica se o nó existe
    def no_existe(self, caminho):
        return self.zk.exists(caminho) is not None
    
    #Função que propaga a loja , deve receber a loja em bytes
    def propaga_loja(self, loja_bytes):
        if self.sucessor != None: #se não for o sucessor
            pass
        elif self.antecessor != None:
            pass
        else:
            self.sock
    
    #Função que retorna se este servidor é a head 
    def is_head(self):
        return self.antecessor == None
    
    #Função que retorna se este servidor é a tail
    def is_tail(self):
        return self.sucessor == None