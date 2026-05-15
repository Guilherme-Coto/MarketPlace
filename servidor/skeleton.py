#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from servidor.rede import TCPSocketServidor
from shared.excepcoes_shared import OpCodes
from shared.excepcoes_shared import OperacaoNaoAutorizada, UtilizadorNaoAutenticado, SerilizacaoInvalida, DesserializacaoInvalida, UtilizadorInvalido, PedidoNaoELista
from servidor.loja import Loja
import struct, pickle
import copy

class Skeleton: 
    def __init__(self, ponto_acesso, processador, HOST_ZOOKEPER):
        self.rede = TCPSocketServidor(ponto_acesso, HOST_ZOOKEPER)
        self.processador = processador
        self.op_codes = OpCodes()
        self.loja = Loja()
        self.rede.set_loja_callback(self.atualiza_loja)

    def atualiza_loja(self, loja_nova):
        self.loja = loja_nova
        self.loja.atualiza()
        print("Loja sincronizada com sucesso.")

    #função que retorna o socket do servidor
    def sock_server(self):
        return self.rede.sock

    #função que aceita um cliente
    def accept(self): 
        return self.rede.adicionar_cliente()

    #função que processa a mensagem recebida
    def processa(self, cliente):
        msg_bytes = self.rede.recebe_comando(cliente)
        if not msg_bytes:
            return False
        
        try:
            mensagem = pickle.loads(msg_bytes) #dá load à mensagem
        except:
            erro = DesserializacaoInvalida()
            self.envia(cliente, [erro.code, erro.dados])
            return True

        tipo = mensagem.get("tipo") if isinstance(mensagem, dict) else None
        dados = mensagem.get("dados") if isinstance(mensagem, dict) else mensagem

        if tipo == "SYNC":
            self.envia(cliente, copy.deepcopy(self.loja))
            return True

        #PODES USAR ISTO PARA DISTINGUIR ESCRITAS E LEITURAS PAAAAAAAAAAAA (ja deixei estes ifs por isso)
        if tipo == "S": #o pedido veio dum servidor
            self.processa_dados(cliente, dados, propagar=True)
        else: #o pedido veio dum cliente externo
            self.processa_dados(cliente, dados, propagar=True)

        return True

    #função que processa os dados da mensagem 
    def processa_dados(self, cliente, mensagem, propagar=False):
        try:
            #verifica se o pedido é uma lista
            if not isinstance(mensagem, list):
                erro = PedidoNaoELista()
                self.envia(cliente, [erro.code, erro.dados])
                return

            #vai buscar o pedido
            pedido = self.op_codes.getComandoPorCodigo(mensagem[0])
            comando = str(pedido)
            
            #verifica se o cliente existe
            if not self.loja.verifica_cliente(mensagem[3]):
                erro = UtilizadorInvalido(mensagem[3])
                self.envia(cliente, [erro.code, erro.dados])
                return

            #verifica a permissão do utilizador
            if self.op_codes.verificarPermissaoComando(comando, mensagem[2]):
                if comando.split("_")[-1] == "CARRINHO":
                    comando += f" {mensagem[3]}"
                for arg in mensagem[1]:
                    comando += f" {arg}"

                resposta = self.processador.processar_comando(comando, self.loja)

                if propagar: #se for preciso propagar a mensagem, ou seja não ser a tail
                    self.rede.propaga_info({"tipo": "S", "dados": mensagem}) #propaga a mensagem para  o próximo

                self.envia(cliente, resposta) #envia a resposta
            #estes dois elses são para tratamento de erros e a propagação não inicia
            elif (mensagem[2] == 0 and not self.op_codes.verificarPermissaoComando(comando, 3)) or \
                (mensagem[2] == 0 and comando == "LISTA_ENCOMENDAS"):
                erro = UtilizadorNaoAutenticado()
                self.envia(cliente, [erro.code, erro.dados]) 
            else:
                erro = OperacaoNaoAutorizada()
                self.envia(cliente, [erro.code, erro.dados])

        except TypeError:
            erro = DesserializacaoInvalida()
            self.envia(cliente, [erro.code, erro.dados])

    #função que envia a resposta para o cliente
    def envia(self, cliente, resposta):
        try: 
            mensagem_bytes = pickle.dumps(resposta,protocol=pickle.HIGHEST_PROTOCOL)
            size_bytes = struct.pack('i',len(mensagem_bytes)) #faz a compressão para bytes
            self.rede.enviar_resposta(cliente,size_bytes,mensagem_bytes) #envia a resposta
        except AttributeError:
            erro = SerilizacaoInvalida()
            reposta = [erro.code, erro.dados]
            mensagem_bytes = pickle.dumps(reposta,protocol=pickle.HIGHEST_PROTOCOL)
            size_bytes = struct.pack('i',len(mensagem_bytes)) #faz a compressão para bytes
            self.rede.enviar_resposta(cliente,size_bytes,mensagem_bytes)

    #função que fecha a conexão do socket
    def close(self): 
        self.rede.close_socket()

    #função que fecha todas as ligações do servidor
    def closeall(self): 
        self.rede.closeall()

    #função que retorna a loja toda
    def get_loja(self):
        return self.loja

    #função que reseta a loja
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
