from shared.socket_utilities import PontoAcesso
from kazoo.client import KazooClient
from zookeper.redecliente import ZooKeeperClient
import sys


def main():
    if len(sys.argv) != 2:
        print("Forneca o ip e o porto")
        sys.exit(1)

    HOST_ZOOKEPER = sys.argv[1]
    redecliente = ZooKeeperClient(HOST_ZOOKEPER)
    while True:
        txt = input("$: ").strip()
        if txt.lower() == "quit":
            break
        comando = txt.split()

        operaco =comando[0].upper()


        if operaco == "CRIA":
            escrita = True
        else:
            escrita = False

        print(f"A enviar '{operaco}' para {'HEAD' if escrita else 'TAIL'}...")
            
        # Aqui podes passar a string ou a lista de argumentos conforme o teu Stub
        resposta = redecliente.enviar_comando(txt, escrita=escrita)


        print(f"resposta> {resposta}")

    redecliente.close()
    
if __name__ == "__main__":
    main()