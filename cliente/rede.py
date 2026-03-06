#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket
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

    def enviar_comando(self, mensagem):
        self.sock.sendall(mensagem.encode())

    def recebe_mensagem(self):
        mensagem = self.sock.recv(1024)
        return mensagem.decode('utf-8')

    def close_socket(self):
        self.sock.close()

    # TODO: A completar