from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient
from zookeper.rede import Rede
import sys, ssl

def main():
    if len(sys.argv) != 3:
        print("Forneca o ip e o porto")
        sys.exit(1)

    try:
        ponto_acesso = PontoAcesso(endereco_ip=sys.argv[1], porto = sys.argv[2])  
        print("SERVIDOR> Configuracao do servidor válida. ")

    except:
        print("Erro ao criar o ponto acesso")
        sys.exit(1)



    HOST_ZOOKEPER = "127.0.0.1:2181"

    #cria o cliente zookeper
    rede = Rede(HOST_ZOOKEPER, ponto_acesso)

    context = ssl.SSLContext(protocol=ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile='zookeper/serv.crt', keyfile='zookeper/serv.key')

    rede.set_after_before()

    rede.coloca_watch("/chain", rede.verifica_chain)

    print("Verificar no zookeper")

    while True:
        
        #txt = input("$: ")
        #if txt == "id":
        #    print("ID deste servidor: ", rede.id)
        #    print("ID Antecessor: ", rede.antecessor)
        #    print("ID Sucessor: ", rede.sucessor)
        #elif txt == "suc":
        #    rede.imprime_ip_sucessor()
        #elif txt == "quit":
        #    break;
        #else:
        #    print("Erro: comando inválido")
        conn, addr = rede.sock.accept()
        try:
            with context.wrap_socket(conn, server_side=True) as sslsock:
                msg = rede.recebe_mensagem(sslsock)
                if msg:
                    print(f"Recebi: {msg}")
                    rede.envia_mensagem(sslsock, "OK")
        except:
            print("NOK")



    rede.disconect()
    
if __name__ == "__main__":
    main()