#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156
import socket, struct, ssl, pickle
from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient

class TCPSocketCliente:
    def __init__(self, ponto_acesso, HOST_ZOOKEPER):
        self.ponto_acesso = ponto_acesso

        self.sock_head = None
        self.sock_tail = None

        self.zk = KazooClient(hosts=HOST_ZOOKEPER)
        self.zk.start()

        self.head = None
        self.tail = None

        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_CLIENT)
        self.context.verify_mode = ssl.CERT_REQUIRED
        self.context.check_hostname = False
        self.context.load_verify_locations(cafile='shared/root.pem')

        self.set_watch()

    def _criar_socket(self, ponto_acesso):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock = self.context.wrap_socket(s, server_hostname='localhost')
        sock.connect((ponto_acesso.endereco_ip, int(ponto_acesso.porto)))
        return sock

    def _fechar_socket(self, sock):
        try:
            if sock:
                sock.close()
        except Exception:
            pass

    def set_watch(self, evento=None):
        filhos = self.zk.get_children("/chain", watch=self.set_watch)

        if not filhos:
            self.head = self.tail = None
            return

        filhos_sort = sorted(filhos)

        data_head, _ = self.zk.get(f"/chain/{filhos_sort[0]}")
        data_tail, _ = self.zk.get(f"/chain/{filhos_sort[-1]}")

        nova_head = pickle.loads(data_head)
        nova_tail = pickle.loads(data_tail)

        # Reconecta head se mudou
        if self.head is None or nova_head.porto != self.head.porto:
            print(f"\nCLIENTE> Head alterada, a ligar a {nova_head.endereco_ip}:{nova_head.porto}")
            self._fechar_socket(self.sock_head)
            self.head = nova_head
            self.sock_head = self._criar_socket(self.head)

        # Reconecta tail se mudou
        if self.tail is None or nova_tail.porto != self.tail.porto:
            print(f"\nCLIENTE> Tail alterada, a ligar a {nova_tail.endereco_ip}:{nova_tail.porto}")
            self._fechar_socket(self.sock_tail)
            self.tail = nova_tail
            # Se head e tail são o mesmo servidor, partilha o socket
            if self.head.porto == self.tail.porto:
                self.sock_tail = self.sock_head
            else:
                self.sock_tail = self._criar_socket(self.tail)

        print(f"Head: {self.head.endereco_ip}:{self.head.porto}")
        print(f"Tail: {self.tail.endereco_ip}:{self.tail.porto}")

    def enviar_comando(self, payload, tipo):
        if tipo == self.head:
            sock = self.sock_head
        else:
            sock = self.sock_tail

        mensagem_bytes = pickle.dumps(payload, protocol=pickle.HIGHEST_PROTOCOL)
        size_bytes = struct.pack('i', len(mensagem_bytes))
        sock.sendall(size_bytes + mensagem_bytes)

    def recebe_mensagem(self, tipo):
        if tipo == self.head:
            sock = self.sock_head
        else:
            sock = self.sock_tail

        mensagem_tamanho = sock.recv(4)
        tamanho = struct.unpack('i', mensagem_tamanho)[0]
        return self.receive_all(sock, tamanho)

    def close(self):
        self._fechar_socket(self.sock_head)
        if self.sock_tail is not self.sock_head:
            self._fechar_socket(self.sock_tail)
        self.zk.stop()
        self.zk.close()

    def receive_all(self, sock, tamanho):
        dados = bytearray()
        while len(dados) < tamanho:
            packet = sock.recv(tamanho - len(dados))
            if not packet:
                raise ConnectionError("Ligação encerrada pelo servidor")
            dados.extend(packet)
        return dados