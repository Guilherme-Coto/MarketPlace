#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from servidor.rede import TCPSocketServidor
from shared.excepcoes_shared import OpCodes
from shared.excepcoes_shared import OperacaoNaoAutorizada, UtilizadorNaoAutenticado, SerilizacaoInvalida, DesserializacaoInvalida, UtilizadorInvalido, PedidoNaoELista
from servidor.loja import Loja
import struct, pickle

class Skeleton: 
    def __init__(self, ponto_acesso, processador, HOST_ZOOKEPER):
        self.rede = TCPSocketServidor(ponto_acesso, HOST_ZOOKEPER)
        self.processador = processador
        self.op_codes = OpCodes()
        self.loja = Loja()

    def sock_server(self):
        return self.rede.sock

    def accept(self): 
        return self.rede.adicionar_cliente()

    def processa(self, cliente): 
        msg_bytes = self.rede.recebe_comando(cliente) #recebe a mensagem em bytes
        
        #Senão tiver recebido nada
        if not msg_bytes:
            return False
        try:
            mensagem = pickle.loads(msg_bytes) #descompacta a mensagem
            print("SERVIDOR> Recebi \'" + str(mensagem) + "\'")

            if not isinstance(mensagem, list):
                erro = PedidoNaoELista()
                resposta = [erro.code,erro.dados]
                self.envia(cliente, resposta)
                return True

            pedido = self.op_codes.getComandoPorCodigo(mensagem[0]) #vai buscar o comando
            comando = str(pedido) #converte para string


            #verifica se o id do utilizador existe
            if not self.loja.verifica_cliente(mensagem[3]):
                erro = UtilizadorInvalido(mensagem[3])
                resposta = [erro.code,erro.dados]
                self.envia(cliente, resposta)
                return True
            
            if self.op_codes.verificarPermissaoComando(comando, mensagem[2]):
                #caso seja sobre o carrinho adiciona o id do cliente à mensagem
                if(comando.split("_")[-1] == "CARRINHO"):
                    comando += f" {mensagem[3]}" 

                for arg in mensagem[1]: #vai percorrer a lista de argumentos
                    comando += f" {arg}"    

                resposta = self.processador.processar_comando(comando, self.loja)
                self.envia(cliente, resposta)

            elif (mensagem[2] == 0 and not self.op_codes.verificarPermissaoComando(comando, 3)) or (mensagem[2] == 0 and comando == "LISTA_ENCOMENDAS"):
                erro = UtilizadorNaoAutenticado()
                reposta = [erro.code,erro.dados]
                self.envia(cliente, reposta)
                return True
            else:
                erro = OperacaoNaoAutorizada()
                reposta = [erro.code,erro.dados]
                self.envia(cliente, reposta)
                return True
        except TypeError:
            erro = DesserializacaoInvalida()
            reposta = [erro.code,erro.dados]
            self.envia(cliente, reposta)
            return True
        
        return True

    def envia(self, cliente, resposta):
        try: 
            mensagem_bytes = pickle.dumps(resposta,protocol=pickle.HIGHEST_PROTOCOL)
            size_bytes = struct.pack('i',len(mensagem_bytes)) #faz a compressão para bytes
            self.rede.enviar_resposta(cliente,size_bytes,mensagem_bytes)
        except AttributeError:
            erro = SerilizacaoInvalida()
            reposta = [erro.code, erro.dados]
            mensagem_bytes = pickle.dumps(reposta,protocol=pickle.HIGHEST_PROTOCOL)
            size_bytes = struct.pack('i',len(mensagem_bytes)) #faz a compressão para bytes
            self.rede.enviar_resposta(cliente,size_bytes,mensagem_bytes)

    def close(self): 
        self.rede.close_socket()

    def closeall(self): 
        self.rede.closeall()

    def get_loja(self):
        return self.loja

    def reset(self):
        self.loja.reset(self.loja)

    #Zookeper

    def coloca_watch(self, caminho):
        self.rede.coloca_watch(caminho)

    def set_after_before(self):
        self.rede.set_after_before()

    #Função que chama a rede para ver se é o servidor é head
    def is_head(self):
        return self.is_head()
    
    #Função que chama a rede para ver se é o servidor é tail
    def is_tail(self):
        return self.is_tail()