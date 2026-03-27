from cliente.rede import TCPSocketCliente
from shared.excepcoes_shared import OpCodes, ComandoDesconhecido, LigacaoInterrompida, TamanhoMensagemInvalido, SerilizacaoInvalida, DesserializacaoInvalida

import struct, pickle #verificar se o pickle vem do stub ou rede

class Stub:

    def __init__(self, ponto_acesso, id_perfil, id_utilizador):
        self.rede = TCPSocketCliente(ponto_acesso)
        self.rede.criar_socket_cliente()
        self.op_codes = OpCodes()
        self.id_cliente = 0
        self.id_perfil = id_perfil
        self.id_utilizador = id_utilizador

    def processa(self, msg_str):
        self.envia(msg_str)
        resposta_str = self.recebe()
        return resposta_str

    def envia(self, msg_str): 
        partes_mensagem = msg_str.split()

        print(f"Enviado: {partes_mensagem}")
        try:
            comando = partes_mensagem[0].upper()
            codigo = self.op_codes.getCodigoPorComando(comando)
            #a estrutura da mensagem é:
            # [codigo pedido,[argumentos], id_perfil, id_utilizador]
            mensagem = [codigo, partes_mensagem[1:], self.id_perfil, self.id_utilizador]
            mensagem_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL)
            size_bytes = struct.pack('i',len(mensagem_bytes))

            self.rede.enviar_comando(size_bytes, mensagem_bytes)
        except KeyError:
            raise ComandoDesconhecido(comando)
        except BrokenPipeError:
            raise LigacaoInterrompida()
        except IndexError:
            raise TamanhoMensagemInvalido()
        except AttributeError:
            raise SerilizacaoInvalida()

    def recebe(self): 
        try: 
            msg_bytes = self.rede.recebe_mensagem()
            resposta = pickle.loads(msg_bytes)
            return resposta
        except TypeError:
            raise DesserializacaoInvalida()


    def close(self): 
        self.rede.close_socket()
