from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient
from zookeper.rede import Rede
import sys, ssl
import socket
import threading

def main():
    if len(sys.argv) != 2:
        print("Forneca o porto")
        sys.exit(1)

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        #vai buscar o ip da máquina
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        ponto_acesso = PontoAcesso(endereco_ip=ip, porto = sys.argv[1])  
        print("SERVIDOR>IP da máquina: ", ip)
        print("SERVIDOR> Configuracao do servidor válida. ")
    except Exception as e:
        print("Erro ao criar o ponto acesso", e)
        sys.exit(1)
    finally:
        s.close()

    HOST_ZOOKEPER = "127.0.0.1:2181"

    #cria o cliente zookeper
    rede = Rede(HOST_ZOOKEPER, ponto_acesso)

    context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile='zookeper/serv.crt', keyfile='zookeper/serv.key')

    rede.set_after_before()

    rede.coloca_watch("/chain", rede.verifica_chain)

    print("Verificar no zookeper")
    

    t1 = threading.Thread(target=trata_conexoes, args=(rede,))
    t1.start()
    t1.join()
    rede.disconect()

    rede.disconect()

def trata_conexoes(rede):
    while True:
        conn, addr = rede.sock.accept()
        # Lança uma thread por conexão para não bloquear
        t = threading.Thread(target=trata_conn, args=(rede, conn))
        t.daemon = True
        t.start()

def trata_conn(rede, conn):
    try:
        with rede.context.wrap_socket(conn, server_side=True) as sslsock:
            msg = rede.recebe_mensagem(sslsock)
            if not msg:
                return

            tipo = msg.get("tipo")
            dados = msg.get("dados")

            if tipo == "C":
                print(f"Recebi do cliente: {dados}")
                rede.adiciona_lista()
                rede.propaga_info(dados)
                rede.envia_mensagem(sslsock, "OK")

            elif tipo == "S":
                print(f"CHAIN> Recebido do antecessor: {dados}")
                rede.adiciona_lista()
                rede.propaga_info(dados)
                rede.envia_mensagem(sslsock, "OK")

    except Exception as e:
        print(f"Erro na conexão: {e}")
               
if __name__ == "__main__":
    main()