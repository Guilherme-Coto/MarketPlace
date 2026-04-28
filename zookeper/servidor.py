from kazoo.client import KazooClient

HOST_ZOOKEPER = "127.0.0.1:2181"

#cria o cliente zookeper
zk = KazooClient(hosts=HOST_ZOOKEPER)
zk.start()

#caso o nó /chain não exista cria-o
if not zk.exists('/chain'):
    zk.create('/chain')

id_servidor = zk.create('/chain/server', ephemeral=True, sequence=True) #deve ser sequencial

print("Verificar no zookeper")
while True:
    pass

zk.stop()
zk.close()