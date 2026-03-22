#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket, struct, pickle #o pickle é para depois
from shared.socket_utilities import PontoAcesso


class TCPSocketCliente:
    """
    Camada Transporte:
    - move strings 
    - não conhece regras de negócio
    - não interpreta comandos
    """

    def __init__(self, ponto_acesso):
        self.ponto_acesso = ponto_acesso
        self.socket = None

    def criar_socket_cliente(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))
        return self.sock

    def enviar_comando(self, size_bytes, msg_bytes):
        mensagem_bytes = mensagem.encode()
        size_bytes = struct.pack('i',len(mensagem_bytes)) #faz a compressão para bytes

        self.sock.sendall(size_bytes) #envia o tamanho da mensagem
        self.sock.sendall(msg_bytes) #envia a mensagem toda

    def recebe_mensagem(self):
        mensagem_tamanho = self.sock.recv(4) #recebe um inteiro com o tamanho a le
        tamanho = struct.unpack('i', mensagem_tamanho)[0] #dá unpack

        mensagem_bytes = self.receive_all(tamanho)
        return mensagem_bytes.decode('utf-8')

    def close_socket(self):
        self.sock.close()

    #Função responsável por receber os dados todos
    def receive_all(self, tamanho):
        mensagem_bytes = b''

        #percorre enquanto o tamanho da mensagem for menor que o esperado
        while len(mensagem_bytes) < tamanho:        
            mensagem_bytes += self.sock.recv(tamanho - len(mensagem_bytes))

        return mensagem_bytes
