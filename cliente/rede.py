#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156
import socket, struct, ssl, pickle
from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient


class TCPSocketCliente:
    def __init__(self, ponto_acesso, HOST_ZOOKEPER):
        #self.ponto_acesso = ponto_acesso isto não é usado para nada perguntar ao stor
        self.sock = None

        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.zk.start()

        self.head = None
        self.tail = None

        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_CLIENT)
        self.context.verify_mode = ssl.CERT_REQUIRED
        self.context.check_hostname = True
        self.context.load_verify_locations(cafile='shared/root.pem')

        self.set_watch() #chama a primeira função watch

    #função que cria o socket que vai conectar ao servidor
    def criar_socket_cliente(self, tipo=None):
        if tipo is None:
            tipo = self.head

        if self.sock:
                self.sock.close()

        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock = self.context.wrap_socket(s, server_hostname='localhost')
        self.sock.connect((tipo.endereco_ip, int(tipo.porto)))

    #função que envia o comando
    def enviar_comando(self, payload, tipo):
        self.criar_socket_cliente(tipo)
        mensagem_bytes = pickle.dumps(payload, protocol=pickle.HIGHEST_PROTOCOL)

        size_bytes = struct.pack('i', len(mensagem_bytes))
            
        self.sock.sendall(size_bytes + mensagem_bytes)

    #função que recebe a mensagem do servidor
    def recebe_mensagem(self):
        mensagem_tamanho = self.sock.recv(4)
        tamanho = struct.unpack('i', mensagem_tamanho)[0]
        return self.receive_all(self.sock, tamanho)

    #função que é chamada sempre que a chain é alterada
    def set_watch(self, evento=None):
        filhos = self.zk.get_children("/chain", watch=self.set_watch)

        #senão tiver filhos não existe nem head nem tail
        if not filhos:
            self.head = self.tail = None
        else:
            filhos_sort = sorted(filhos) #ordena a chain
            
            data_head, _ = self.zk.get(f"/chain/{filhos_sort[0]}") 
            data_tail, _ = self.zk.get(f"/chain/{filhos_sort[-1]}")

            nova_head = pickle.loads(data_head) 
            self.tail = pickle.loads(data_tail)

            # se a head mudou e já temos socket, reconecta
            if self.head is not None and nova_head.porto != self.head.porto:
                print("CLIENTE> A Head foi alterada, a reconectar...")
                self.head = nova_head #define a nova head
                self.reconectar() #chama a função que reconecta o socket
            else:
                self.head = nova_head

            print(f"\nHead {self.head.endereco_ip}:{self.head.porto}")
            print(f"Tail {self.tail.endereco_ip}:{self.tail.porto}")

    #função que faz a reconexão do socket 
    def reconectar(self):
        try:
            if self.sock: #fecha o socket anterior caso esteja aberto
                self.sock.close()
        except:
            print("Erro ao fechar o socket")

        self.criar_socket_cliente() #faz a conexão à nova head
        print("CLIENTE> Reconectado à nova head.")

    #função que fecha o socket
    def close(self):
        self.zk.stop()
        self.zk.close()

    #função que trata de receber todos os dados da mensagem
    def receive_all(self, sock, tamanho):
        dados = bytearray()
        while len(dados) < tamanho:
            packet = sock.recv(tamanho - len(dados))
            dados.extend(packet)
        return dados
