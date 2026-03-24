from cliente.rede import TCPSocketCliente
from  shared.socket_utilities import PontoAcesso
from shared.excepcoes_shared import OpCodes

import struct, pickle #verificar se o pickle vem do stub ou rede

class Stub:

    def __init__(self, ponto_acesso):
        self.rede = TCPSocketCliente(ponto_acesso)
        self.rede.criar_socket_cliente()
        self.op_codes = OpCodes()

    def processa(self, msg_str):
        self.envia(msg_str)
        resposta_str = self.recebe()
        return resposta_str

    def envia(self, msg_str): 
        partes_mensagem = msg_str.split()
        print(partes_mensagem)
        codigo = self.op_codes.HANDLERS_PEDIDOS[partes_mensagem[0]]
        #a estrutura da mensagem é:
        # [codigo pedido,[argumentos], id_perfil, id_utilizador]
        mensagem = [codigo, partes_mensagem[1:], 1, 1] 
        mensagem_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL)
        size_bytes = struct.pack('i',len(mensagem_bytes))

        
        self.rede.enviar_comando(size_bytes, mensagem_bytes)

    def recebe(self): 
        bytes = self.rede.recebe_mensagem()
        resposta_str = bytes.decode()
        return resposta_str

    def close(self): 
        self.rede.close_socket()