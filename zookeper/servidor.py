from kazoo.client import KazooClient
from rede import Rede

#Função que verifica a alteração
def verifica_no():
    pass

#Função que faz a escrita
def escreve():
    pass

#Função que faz a leitura
def leitura():
    pass

lista_compras = []

HOST_ZOOKEPER = "127.0.0.1:2181"

#cria o cliente zookeper
rede = Rede(HOST_ZOOKEPER)
rede.connect_zookeper()

#caso o nó /chain não exista cria-o
if not rede.no_existe("/chain"):
    rede.create_no("/chain")

rede.coloca_watch("/chain", rede.verifica_chain)

print("Verificar no zookeper")

while True:
    txt = input("$: ")
    if txt == "mkdir":
        rede.create_no_sequencial("/server")
    else:
        print("Erro: comando inválido")

zk.stop()
zk.close()