#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from sys import argv
import sys
from  shared.socket_utilities import PontoAcesso
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.excepcoes_shared import ComandoDesconhecido, LigacaoInterrompida, TamanhoMensagemInvalido, SerilizacaoInvalida, DesserializacaoInvalida, PerfilInvalido
from cliente.stub import Stub
from cliente.interpretador import Interpretador

def main():
    if len(argv) != 4:
        print("CLIENTE> Uso: python -m cliente.main <porto> <id_perfil> <id_utilizador>")
        sys.exit(1)

    try: 
        # valida endereco_ip e porto (se erro ExcepcaoIPInvalido ou ExcepcaoPortoInvalido)
        ponto_acesso = PontoAcesso(endereco_ip = 'localhost', porto = argv[1])
        print("CLIENTE> Configuracao do servidor válida. ")
        print("CLIENTE> Iniciando aplicação do lado do cliente. ")
    except ExcepcaoConfiguracaoInvalida  as e: 
        print("CLIENTE>", e)
        sys.exit(1) 

    # TODO: chama funcoes no cliente para contactar o servidor e enviar mensagens
    #cliente = TCPSocketCliente(ponto_acesso)
    
    stub = Stub(ponto_acesso, int(argv[2]), int(argv[3]))
    intrepertador = Interpretador()

    while True:
        if int(argv[3]) is None or not (0 <= int(argv[3]) <= 3):
                erro = PerfilInvalido(argv[2])
                print("CLIENTE>", erro.msg)
                sys.exit(1)
                
        comando = input("CLIENTE> Escreva mensagem>")

        if comando.strip().upper()== "exit":
            sys.exit(1)
        try:
            resposta = stub.processa(comando)
            output = intrepertador.recebe_resposta(resposta)
            print('ClIENTE>: %s' % output )
        except ComandoDesconhecido as e:
            print("CLIENTE>", e.msg)
        except LigacaoInterrompida as e:
            print("CLIENTE>", e.msg)
            sys.exit(1)
        except TamanhoMensagemInvalido as e:
            print("CLIENTE>", e.msg)
        except SerilizacaoInvalida as e:
            print("CLIENTE>", e.msg)
        except DesserializacaoInvalida as e:
            print("CLIENTE>", e.msg)
    
    stub.close()


if __name__ == "__main__":
    main()