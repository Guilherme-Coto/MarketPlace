#Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156
import sys
from servidor.processador import Processador
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.socket_utilities import PontoAcesso
from select import select
from servidor.skeleton import Skeleton

def main():
    if len(sys.argv) != 3:
        print("SERVIDOR> Uso: python -m servidor.main <endereço_ip> <porto>")
        sys.exit(1)

    HOST_ZOOKEPER = "127.0.0.1:2181"

    processador = Processador()    

    try:
        ponto_acesso = PontoAcesso(endereco_ip=sys.argv[1], porto = sys.argv[2])  
        print("SERVIDOR> Configuracao do servidor válida. ")
    except ExcepcaoConfiguracaoInvalida as e:
        print("SERVIDOR>", e)
        sys.exit(1)

    skeleton = Skeleton(ponto_acesso, processador, HOST_ZOOKEPER)
    
    socket_servidor = skeleton.sock_server()
    listen_sockets = [socket_servidor, sys.stdin] #socket de escuta

    skeleton.set_after_before()
    skeleton.coloca_watch("/chain")

    while True: 
        if skeleton.is_head: #só entra neste processo caso o servidor seja a head
            ready,_,_ = select(listen_sockets, [], [])

            for fd in ready:
                if fd == socket_servidor:
                    listen_sockets.append(skeleton.accept()) #aceita a ligação
                elif fd == sys.stdin:
                    comando = sys.stdin.readline().strip().upper()
                    if comando == "EXIT":
                        print("SERVIDOR> A encerrar...")
                        for s in listen_sockets:
                            s.close()
                        sys.exit(0)
                    elif comando == "RESET":
                        print("SERVIDOR> A loja fez reset")
                        skeleton.reset()
                    
                else:
                    print("SERVIDOR> Servidor pronto para receber comandos simulado. ")
                    comando = skeleton.processa(fd) #recebe o pedido e processa-o
                    if not comando:
                        fd.close()
                        listen_sockets.remove(fd)

if __name__ == "__main__":
    main()