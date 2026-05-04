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
rede.set_head_tail()

rede.coloca_watch("/chain", rede.verifica_chain)

print("Verificar no zookeper")

while True:
    txt = input("$: ")
    if txt == "id":
        print("ID deste servidor: ", rede.id)
        print("ID HEAD: ", rede.head)
        print("ID TAIL: ", rede.tail)

    elif txt == "quit":
        break;
    else:
        print("Erro: comando inválido")

rede.disconect()