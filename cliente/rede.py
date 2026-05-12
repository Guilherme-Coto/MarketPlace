#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket, struct, ssl, pickle #o pickle é para depois
from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient


class TCPSocketCliente:
    """
    Camada Transporte:
    - move strings 
    - não conhece regras de negócio
    - não interpreta comandos
    """

    def __init__(self, ponto_acesso, HOST_ZOOKEPER):
        self.ponto_acesso = ponto_acesso
        self.socket = None

        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.zk.start()

        self.head = None
        self.tail = None

        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_CLIENT)
        self.context.verify_mode = ssl.CERT_REQUIRED
        self.context.check_hostname = True
        self.context.load_verify_locations(cafile='shared/root.pem')

        self.set_watch()

    def criar_socket_cliente(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))

    def enviar_comando(self, size_bytes, msg_bytes):
        self.sock.sendall(size_bytes) #envia o tamanho da mensagem
        self.sock.sendall(msg_bytes) #envia a mensagem toda

    def recebe_mensagem(self):
        mensagem_tamanho = self.sock.recv(4) #recebe um inteiro com o tamanho a le
        tamanho = struct.unpack('i', mensagem_tamanho)[0] #dá unpack

        mensagem_bytes = self.receive_all(tamanho)
        return mensagem_bytes

    def set_watch(self, evento=None):
        filhos = self.zk.get_children("/chain", watch=self.set_watch)

        if not filhos:
            self.head = self.tail = None
        else:
            filhos_sort = sorted(filhos)

            head = filhos_sort[0]
            tail = filhos_sort[-1]

            data_head, _ = self.zk.get(f"/chain/{head}")
            data_tail, _ = self.zk.get(f"/chain/{tail}")

            self.head = pickle.loads(data_head)
            self.tail = pickle.loads(data_tail)

            print(f"\nHead {self.head.endereco_ip}:{self.head.porto}")
            print(f"Tail {self.tail.endereco_ip}:{self.tail.porto}")


    def close_socket(self):
        self.sock.close()

    #Função responsável por receber os dados todos
    def receive_all(self, tamanho):
        mensagem_bytes = b''

        #percorre enquanto o tamanho da mensagem for menor que o esperado
        while len(mensagem_bytes) < tamanho:        
            mensagem_bytes += self.sock.recv(tamanho - len(mensagem_bytes))

        return mensagem_bytes
