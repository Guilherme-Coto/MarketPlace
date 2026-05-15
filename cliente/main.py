#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

from sys import argv
import sys, socket
from  shared.socket_utilities import PontoAcesso
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.excepcoes_shared import *
from cliente.stub import Stub
from cliente.interpretador import Interpretador

def main():
    if len(argv) != 5:
        print("CLIENTE> Uso: python -m cliente.main <porto> <zookeper> <id_perfil> <id_utilizador>")
        sys.exit(1)

    try: 
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        #vai buscar o ip da máquina
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        ponto_acesso = PontoAcesso(endereco_ip=ip, porto = sys.argv[1])  
        # valida endereco_ip e porto (se erro ExcepcaoIPInvalido ou ExcepcaoPortoInvalido)
        print("CLIENTE> Configuracao do servidor válida. ")
        print("CLIENTE> Iniciando aplicação do lado do cliente. ")
    except ExcepcaoConfiguracaoInvalida  as e: 
        print("CLIENTE>", e)
        sys.exit(1) 

    #IP e porto do zookeper
    HOST_ZOOKEPER = sys.argv[2]

    stub = Stub(ponto_acesso, int(argv[3]), int(argv[4]), HOST_ZOOKEPER)
    intrepertador = Interpretador()

    while True:
        if int(argv[3]) is None or not (0 <= int(argv[3]) <= 3):
                erro = PerfilInvalido(argv[3])
                print("CLIENTE>", erro.msg)
                sys.exit(1)

        comando = input("CLIENTE> Escreva mensagem>")

        if comando.strip().upper()== "exit":
            sys.exit(1)
        try:
            resposta = stub.processa(comando) #vai enviar o comando para o stub
            output = intrepertador.recebe_resposta(resposta) #transforma a resposta em output para o cliente
            print('ClIENTE> %s' % output )
        except TimeoutError:
            erro = TimeoutComunicacao()
            print("CLIENTE>", erro.msg)
            sys.exit(1)
        except LigacaoInterrompida as e:
            print("CLIENTE>", e.msg)
            sys.exit(1)
        except (ExcepcaoNegocio, ExcepcaoValidacao, ExcepcaoComando, ExcepcaoInterna) as e:
            print("CLIENTE>", e.msg)
        except KeyboardInterrupt:
            print("CLIENTE> O cliente foi interrompido por ação do mesmo.")

    stub.close()


if __name__ == "__main__":
    main()