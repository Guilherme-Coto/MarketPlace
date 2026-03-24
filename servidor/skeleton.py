from servidor.rede import TCPSocketServidor
from servidor.processador import Processador
from shared.excepcoes_shared import OpCodes
import struct, pickle

class Skeleton: 

    def __init__(self, ponto_acesso, processador):
        self.rede = TCPSocketServidor(ponto_acesso)
        self.processador = processador
        self.op_codes = OpCodes()

    def sock_server(self):
        return self.rede.sock

    def accept(self): 
        return self.rede.adicionar_cliente()

    def processa(self, cliente): 
        msg_bytes = self.rede.recebe_comando(cliente)
        if not msg_bytes:
            return False

        #comando = msg_bytes.decode()
        for p, valor in self.op_codes.HANDLERS_PEDIDOS.items():
            if valor == msg_bytes[0]:
                pedido = p

        comando = str(pedido)

        for arg in msg_bytes[1]:
            comando += f" {arg}"    

        print(comando)
        resposta = self.processador.processar_comando(comando)
        print(resposta)
        self.envia(cliente, resposta)
        return True

    def envia(self, cliente, msg_str): 
        mensagem_bytes = msg_str.encode()
        #print("Estou a enviar", msg_str) ---> é oq mostar no servidor o print que o cliente vai receber
        #bytes = msg_str.encode()
        self.rede.enviar_resposta(cliente, mensagem_bytes)

    def close(self): 
        self.rede.close_socket()

    def closeall(self): 
        self.rede.closeall()