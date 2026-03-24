#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import socket
import struct, pickle
from shared.socket_utilities import PontoAcesso
from servidor.processador import Processador


class TCPSocketServidor:
    """
    Camada Transporte:
    - não interpreta comandos
    - não chama Loja
    - não faz validações de negócio
    - só move strings
    """

    def __init__(self, ponto_acesso):
        self.ponto_acesso = ponto_acesso
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self.sock.bind((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))
        self.sock.listen(0)

    # TODO: A eliminar (código auxiliar)
    #def simula_cliente(self):
    #   return input("SERVIDOR> Escreva mensagem>")

    #def criar_socket_escuta_servidor(self):
    #    self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    #    self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    #    self.sock.bind((self.ponto_acesso.endereco_ip, int(self.ponto_acesso.porto)))
    #    self.sock.listen(0)
    #    return self.sock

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
        
        mensagem = pickle.loads(mensagem_bytes)
        print("Recebi \'" + str(mensagem) + "\'")

        return mensagem

    def enviar_resposta(self, cliente, mensagem):
        #mensagem_bytes = mensagem.encode()
        size_bytes = struct.pack('i',len(mensagem)) #faz a compressão para bytes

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