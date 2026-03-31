from cliente.rede import TCPSocketCliente
from shared.excepcoes_shared import *
import struct, pickle #verificar se o pickle vem do stub ou rede

class Stub:

    def __init__(self, ponto_acesso, id_perfil, id_utilizador):
        self.rede = TCPSocketCliente(ponto_acesso)
        self.rede.criar_socket_cliente()
        self.op_codes = OpCodes()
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
            # a estrutura da mensagem é:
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

    #função que comunica com o servidor para ver se o cliente existe
    #esta função é separada da principal para não haver verificação constante na função principal
    def verifica_identidade(self):
        mensagem = [10000, [], self.id_perfil, self.id_utilizador] #envia a mensagem de login
        mensagem_bytes = pickle.dumps(mensagem, protocol=pickle.HIGHEST_PROTOCOL)
        size_bytes = struct.pack('i',len(mensagem_bytes))

        self.rede.enviar_comando(size_bytes, mensagem_bytes)

    def recebe(self): 
        try: 
            msg_bytes = self.rede.recebe_mensagem()
            resposta = pickle.loads(msg_bytes)
            print(f"reposta do stub: {resposta}")
            dados = resposta[1]
            codigo_de_erro = resposta[0]

            if codigo_de_erro == 20000:
                return True

            if codigo_de_erro >= 3000:
                erros = {
                    #exceções de negócio
                    30110: CategoriaJaExiste,
                    30310: CategoriaNaoExiste,
                    30311: CategoriaComProdutos,
                    30410: ProdutoJaExiste,
                    30610: ProdutoNaoExiste,
                    31010: ClienteNaoExiste,
                    30810: EmailJaExiste,
                    31013: StockInsuficiente,
                    31112: ProdutoNaoNoCarrinho,
                    31311: CarrinhoVazio,
                    31312: FalhaEncomenda,
                    31401: ErroGeralListarEncomendas,
                    #exceções de validação
                    39915: TipoArgumentoInvalido,
                    30414: NomeProdutoInvalido,
                    30112: NomeCategoriaVazio,
                    30111: NomeCategoriaInvalido,
                    39916: ValorArgumentoInvalido,
                    30412: PrecoInvalido,
                    30413: QuantidadeInvalida,
                    31012: QuantidadeCarrinhoInvalida,
                    30811: NomeClienteInvalido,
                    30812: EmailInvalido,
                    30813: PasswordInvalida,
                    30611: ValorIncrementoInvalido,
                    #exceções internas
                    39928: ErroInterno,
                    39920: OperacaoNaoAutorizada,
                    39921: UtilizadorNaoAutenticado,
                    39912: LigacaoInterrompida,
                    39910: TamanhoMensagemInvalido,
                    39908: SerilizacaoInvalida,
                    39909: DesserializacaoInvalida,
                    39906: PerfilInvalido,
                    39907: UtilizadorInvalido,
                    #exceções de comandos
                    39901: ComandoDesconhecido,
                    39902: ComandoMalFormado,
                    39918: ComandoVazio,
                    39914: NumeroArgumentosInvalido
                }
                if codigo_de_erro in erros:
                    raise erros[codigo_de_erro](*dados)
          
            return resposta
        except pickle.UnpicklingError:
            raise DesserializacaoInvalida()


    def close(self): 
        self.rede.close_socket()
