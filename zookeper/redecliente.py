from kazoo.client import KazooClient
import pickle, sys, struct, ssl, socket

class ZooKeeperClient:
    def __init__(self, zk_ip):
        self.zk = KazooClient(hosts=zk_ip)
        self.zk.start()

        self.head = None
        self.tail = None

        self.context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_CLIENT)
        self.context.verify_mode = ssl.CERT_REQUIRED
        self.context.check_hostname = True
        self.context.load_verify_locations(cafile='zookeper/root.pem')

        self._set_watch()
    
    def _set_watch(self, evento=None):
        filhos = self.zk.get_children("/chain", watch=self._set_watch)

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

            print("HEAD: ", self.head)

            print(f"\nHead {self.head.endereco_ip}:{self.head.porto}")
            print(f"Tail {self.tail.endereco_ip}:{self.tail.porto}")
        
       
    def enviar_comando(self, comando, escrita):
        if escrita:
            tipo = self.head
        else:
            tipo = self.tail
        
        print(f"TESTE> A enviar para {tipo} no porto: {tipo.porto}")
        with socket.create_connection((tipo.endereco_ip, int(tipo.porto)), timeout=5) as sock:
                with self.context.wrap_socket(sock, server_hostname='localhost') as sslsock:
                    
                    # Envolve o comando no dicionário com tipo "C" de cliente
                    mensagem = {"tipo": "C", "dados": comando}
                    
                    m_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL)
                    sslsock.sendall(struct.pack('i', len(m_bytes)) + m_bytes)
                    
                    return self.receber_resposta(sslsock)
                    
    def receber_resposta(self, sslsock, tamanho_header=4):
        mensagem_tamanho_bytes = self.receive_all(sslsock, tamanho_header)
        tamanho = struct.unpack('i', mensagem_tamanho_bytes)[0]
        mensagem_bytes = self.receive_all(sslsock, tamanho)
        return pickle.loads(mensagem_bytes)
    
    def receive_all(self, sock, tamanho):
        dados = bytearray()
        while len(dados) < tamanho:
            packet = sock.recv(tamanho - len(dados))
            dados.extend(packet)
        return dados
    
    def close(self):
        self.zk.stop()
        self.zk.close()
