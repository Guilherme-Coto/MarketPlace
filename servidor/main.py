#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

import sys
from servidor.processador import Processador
from servidor.rede import TCPSocketServidor
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.socket_utilities import PontoAcesso
from select import select
from servidor.skeleton import Skeleton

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

    skeleton = Skeleton(ponto_acesso, processador)
    
    socket_servidor = skeleton.sock_server()
    listen_sockets = [socket_servidor] #socket de escuta

    
    while True: 
        ready,_,_ = select(listen_sockets, listen_sockets, listen_sockets)

        for fd in ready:
            if fd == socket_servidor:
                #listen_sockets.append(servidor.adicionar_cliente()) #aceita a ligação
                listen_sockets.append(skeleton.accept())
            elif fd == sys.stdin:
                break
            else:
                print("SERVIDOR> Servidor pronto para receber comandos simulado. ")
                comando = skeleton.processa(fd) #recebe o pedidoi
                if not comando:
                    fd.close()
                    listen_sockets.remove(fd)
                #comando = servidor.recebe_comando(fd) #recebe o pedidoi
                #if comando:
                #    if comando.strip().upper() == 'EXIT':
                #        servidor.close_socket()
                        #sys.exit(1)
                    
                #    resposta = processador.processar_comando(comando) #processa o pedido
                #    servidor.enviar_resposta(fd, resposta) #envia a resposta
                #else:
                #    fd.close() #fecha a ligação
                #    listen_sockets.remove(fd) #remove da lista de sockets

if __name__ == "__main__":
    main()