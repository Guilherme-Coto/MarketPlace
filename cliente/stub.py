from rede import TCPSocketCliente

class Stub:

    def __init__(self, HOST, PORT):
        self.rede = Rede(HOST, PORT)
        
    def processa(self, msg_str):
        self.envia(msg_str)
        resposta_str = self.recebe()
        print ('Recebi: %s' % resposta_str)

    def envia(self, msg_str): 
        mensagem_bytes = msg_str.encode()
        size_bytes = struct.pack('i',len(mensagem_bytes))
        self.TCPSocketCliente.enviar_comando(size_bytes, mensagem_bytes)

    def recebe(self): 
        bytes = self.TCPSocketCliente.recebe()
        resposta_str = bytes.decode()
        return resposta_str

    def close(self): 
        self.rede.close()