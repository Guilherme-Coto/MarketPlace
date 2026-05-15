import sys
import threading, socket
from servidor.processador import Processador
from shared.excepcoes import ExcepcaoConfiguracaoInvalida
from shared.socket_utilities import PontoAcesso
from servidor.skeleton import Skeleton

def main():
    if len(sys.argv) != 2:
        print("SERVIDOR> Uso: python -m servidor.main <porto> <ipzookeper:porto>")
        sys.exit(1)

    HOST_ZOOKEPER = "127.0.0.1:2181"

    processador = Processador()    

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        #vai buscar o ip da máquina
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        ponto_acesso = PontoAcesso(endereco_ip=ip, porto = sys.argv[1])  
        print("SERVIDOR> Configuracao do servidor válida.")
    except ExcepcaoConfiguracaoInvalida as e:
        print("SERVIDOR>", e)
        sys.exit(1)

    skeleton = Skeleton(ponto_acesso, processador, HOST_ZOOKEPER)
    skeleton.set_after_before()
    skeleton.coloca_watch("/chain")

    #esta thread aceita conexões
    t_rede = threading.Thread(target=aceita_conexoes, args=(skeleton,), daemon=True)
    t_rede.start()

    while True:
        comando = sys.stdin.readline().strip().upper()
        if comando == "EXIT":
            print("SERVIDOR> A encerrar...")
            skeleton.disconect()
            sys.exit(0)
        elif comando == "RESET":
            print("SERVIDOR> A loja fez reset")
            skeleton.reset()

#função responsável por aceitar as conexões
def aceita_conexoes(skeleton):
    while True:
        conn, addr = skeleton.rede.sock.accept()
        t = threading.Thread(target=trata_conn, args=(skeleton, conn), daemon=True)
        t.start()

#função que faz o tratamento da conexão
def trata_conn(skeleton, conn):
    try:
        with skeleton.rede.context.wrap_socket(conn, server_side=True) as sslsock:
            while True: #faz com que a conexão fique aberta com o cliente
                resultado = skeleton.processa(sslsock) #processa o resultado
                if not resultado: #caso não receba nada fecha a conexão 
                    break #isto vai acontecer com a conexão com os outros servidores
    except Exception as e:
        pass #se meter o print às vezes imprime umas exceções mas não terminam

if __name__ == "__main__":
    main()