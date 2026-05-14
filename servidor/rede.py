#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket
import struct
import ssl
import pickle #perguntar ao stor se posso ter aqui o pickle !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
from shared.socket_utilities import PontoAcesso
from servidor.processador import Processador
from kazoo.client import KazooClient
from kazoo.exceptions import NoNodeError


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

        num_cert = str(self.ponto_acesso.porto)[-1] 
    
        cert_path = f'servidor/certificados/serv{num_cert}.crt'
        key_path = f'servidor/certificados/serv{num_cert}.key'

        #SSL
        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
        self.context.verify_mode = ssl.CERT_NONE
        self.context.load_cert_chain(certfile=cert_path, keyfile=key_path)

        #Configura o zookeper
        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.id = self.connect_zookeper()
        self.antecessor = None
        self.sucessor = None

        self.atualizado = False

        self.sslsock_ativo = None

    #função que adiciona um cliente ao servidor
    def adicionar_cliente(self):
        (conn_sock, (addr, port)) = self.sock.accept()
        print('SERVIDOR> Servidor ligado a %s no porto %s' % (addr, port))
        return conn_sock

    #função que recebe o comando 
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
            try:
                caminho = f"/chain/server-{str(self.antecessor).zfill(10)}"
                data_antecessor, _ = self.zk.get(caminho)
                ip_antecessor = pickle.loads(data_antecessor)
                if not self.atualizado:
                    loja = self.pede_loja_ao_antecessor(ip_antecessor)
                    if loja is not None:
                        self.loja_callback(loja)  # callback definida no skeleton
                    self.atualizado = True
            except NoNodeError:
                print(f"Antecessor {self.antecessor} já não existe, a recalcular...")
                self.antecessor = None
                self.set_after_before()
                return

        #vai buscar o ip do sucessor
        if self.sucessor is not None:
            try:
                caminho = f"/chain/server-{str(self.sucessor).zfill(10)}"
                data_sucessor, _ = self.zk.get(caminho)
                ip_sucessor = pickle.loads(data_sucessor)
            except NoNodeError:
                print(f"Sucessor {self.sucessor} já não existe, a recalcular...")
                self.sucessor = None
                self.set_after_before()  # recalcula com a chain atualizada
                return


    #Função que verifica se o nó existe
    def no_existe(self, caminho):
        return self.zk.exists(caminho) is not None
    
    #Função que retorna se este servidor é a head 
    def is_head(self):
        return self.antecessor == None
    
    #Função que retorna se este servidor é a tail
    def is_tail(self):
        return self.sucessor == None
    
    #Função da rede que propaga a informação
    def propaga_info(self, mensagem):
        if self.sucessor is not None:
            filhos = self.zk.get_children("/chain") #vai buscar os filhos da chain
            for filho in filhos:
                if int(filho.split('-')[-1]) == self.sucessor:
                    dados, _ = self.zk.get(f"/chain/{filho}")
                    sucessor = pickle.loads(dados) #vai buscar o ip e porto do sucessor

                    try:
                        #SSL do socket interno 
                        context_cliente = ssl.create_default_context()
                        context_cliente.check_hostname = False
                        context_cliente.verify_mode = ssl.CERT_NONE

                        #abre uma conexão para o próximo servidor
                        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                            with context_cliente.wrap_socket(s) as ss: #envolve com o ssl
                                ss.connect((sucessor.endereco_ip, int(sucessor.porto))) #conecta ao servidor sucessor
                                mensagem_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL) 
                                ss.sendall(struct.pack('i', len(mensagem_bytes)) + mensagem_bytes) #envia a mensagem
                                tamanho = struct.unpack('i', ss.recv(4))[0] #recebe a mensagem
                                self.receive_all(ss, tamanho)
                                print(f"Propagado para sucessor {self.sucessor}") #informa que a mensagem foi passa adiante
                    except Exception as e:
                        print(f"Erro na propagação: {e}")
                    break
        else:
            print("Sou a tail, propagação completa.") #se for a tail informa que chegou ao fim
            return True
        
    def pede_loja_ao_antecessor(self, ponto_acesso_antecessor):
        """Conecta ao antecessor e pede uma cópia do estado da loja"""
        try:
            context_cliente = ssl.create_default_context()
            context_cliente.check_hostname = False
            context_cliente.verify_mode = ssl.CERT_NONE

            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                with context_cliente.wrap_socket(s) as ss:
                    ss.connect((ponto_acesso_antecessor.endereco_ip,
                                int(ponto_acesso_antecessor.porto)))
                    
                    # Envia pedido especial de sincronização
                    pedido = pickle.dumps({"tipo": "SYNC"}, protocol=pickle.HIGHEST_PROTOCOL)
                    ss.sendall(struct.pack('i', len(pedido)) + pedido)
                    
                    # Recebe a loja serializada
                    tamanho = struct.unpack('i', ss.recv(4))[0]
                    dados = self.receive_all(ss, tamanho)
                    loja = pickle.loads(dados)
                    print("Estado da loja recebido do antecessor.")
                    return loja
        except Exception as e:
            print(f"Erro ao pedir loja ao antecessor: {e}")
            return None

    def set_loja_callback(self, callback):
        """Guarda a referência à função que atualiza a loja no skeleton"""
        self.loja_callback = callback
