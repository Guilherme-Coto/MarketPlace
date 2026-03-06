#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import sys
from servidor.processador import Processador
from servidor.rede import TCPSocketServidor
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.socket_utilities import PontoAcesso

def main():

    if len(sys.argv) != 2:
        print("SERVIDOR> Uso: python -m servidor.main <porto>")
        sys.exit(1)

    processador = Processador()
    try:
        ponto_acesso = PontoAcesso(endereco_ip='localhost', porto = sys.argv[1])  
        print("SERVIDOR> Configuracao do servidor válida. ")

    except ExcepcaoConfiguracaoInvalida as e:
        print("SERVIDOR>", e)
        sys.exit(1)

    servidor = TCPSocketServidor(ponto_acesso)
    servidor.criar_socket_escuta_servidor()
    #TODO: chamar funcoes de rede do servidor ...
    #TODO: apagar e substituir código abaixo por código de sockets
    
    while True: 
        print("SERVIDOR> Servidor pronto para receber comandos simulado. ")
        cliente = servidor.adicionar_cliente()
        comando = servidor.recebe_comando(cliente)

        if comando.strip().upper() == 'EXIT':
            servidor.close_socket()
            sys.exit(1)

        resposta = processador.processar_comando(comando)
        servidor.enviar_resposta(cliente, resposta)
        cliente.close()

if __name__ == "__main__":
    main()