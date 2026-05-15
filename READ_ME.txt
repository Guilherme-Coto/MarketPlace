Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

---------------------------------
    Como executar o programa
---------------------------------

1. Servidor:
    python -m servidor.main <porto> <ip:porto zookeeper>

É preciso passar o ip:porto do zookeeper neste formato, aqui está um exemplo:
    python -m servidor.main 8000 127.0.0.1:2181

1.1. Certificados:

Para os efeitos dos certificados, geramos 10 certificados para este projeto. Para ir buscar os 
certificado, o programa vai pelo último dígito do porto. O porto 8000 acede ao certificado 0, o 
porto 8001 acede ao certificado 1, e por aí vai até ao 9. 
Isto encontra-se no __init__ da rede.py do servidor.

2. Cliente:
    python -m cliente.main <porto> <ip:porto zookeeper> <id_perfil> <id_utilizador>

É preciso passar o ip:porto do zookeeper neste formato, aqui está um exemplo:
    python -m cliente.main 8000 127.0.0.1:2181 3 4 (vai abrir um adminsitrador.)

2.1. Perfis definidos:

Como na fase 2, existem quatro perfis:

0 (cliente anónimo)
1 (cliente registado)
2 (funcionário)
3 (administrador)
        
