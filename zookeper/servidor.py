from kazoo.cliente import KazooCliente


HOST_ZOOKEPER = "127.0.0.1:2181"

#cria o cliente zookeper
zh = KazooCliente(hosts=HOST_ZOOKEPER)
zh.start()

#caso o nó /chain não exista cria-o
if not zh.exists('/chain'):
    zh.create('/chain')

zh.stop()
zh.close()