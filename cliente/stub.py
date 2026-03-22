from cliente.rede import TCPSocketCliente
from  shared.socket_utilities import PontoAcesso
import struct

class Stub:

    def __init__(self, ponto_acesso):
        self.rede = TCPSocketCliente(ponto_acesso)
        self.rede.criar_socket_cliente()

    def processa(self, msg_str):
        self.envia(msg_str)
        resposta_str = self.recebe()
        print ('Recebi: %s' % resposta_str)
        return resposta_str

    def envia(self, msg_str): 
        mensagem_bytes = msg_str.encode()
        size_bytes = struct.pack('i',len(mensagem_bytes))
        self.rede.enviar_comando(size_bytes, mensagem_bytes)

    def recebe(self): 
        bytes = self.rede.recebe_mensagem()
        resposta_str = bytes.decode()
        return resposta_str

    def close(self): 
        self.rede.close_socket()