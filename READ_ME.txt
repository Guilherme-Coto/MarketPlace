Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

---------------------------------
    Como executar o programa
---------------------------------

1. Ambiente virtual e zookeeper:

1.1. Ambiente Virtual: 

Na pasta raiz do projeto crie um ambiente virtual com:
    python -m venv venv 
Em seguida:
    source venv/bin/activate
E por fim:
    pip install kazoo

NOTA: Todos os terminais devem ser corridos no ambiente virtual.

1.2. Zookeeper:

Na pasta onde se encontra o zookeeper deve-o ter iniciado. O script para iniciar é:
    zkServer.sh start

2. Servidor:
    python -m servidor.main <porto> <ip:porto zookeeper>

É preciso passar o ip:porto do zookeeper neste formato, aqui está um exemplo:
    python -m servidor.main 8000 127.0.0.1:2181

2.1. Certificados:

Para os efeitos dos certificados, geramos 10 certificados para este projeto. Para ir buscar os 
certificado, o programa vai pelo último dígito do porto. O porto 8000 acede ao certificado 0, o 
porto 8001 acede ao certificado 1, e por aí vai até ao 9. 
Isto encontra-se no __init__ da rede.py do servidor.

3. Cliente:
    python -m cliente.main <porto> <ip:porto zookeeper> <id_perfil> <id_utilizador>

É preciso passar o ip:porto do zookeeper neste formato, aqui está um exemplo:
    python -m cliente.main 8000 127.0.0.1:2181 3 4 (vai abrir um adminsitrador.)

3.1. Perfis definidos:

Como na fase 2, existem quatro perfis:

0 (cliente anónimo)
1 (cliente registado)
2 (funcionário)
3 (administrador)
        
3.2. Para um cliente e as suas operações estarem associadas ao seu id, deve ser passado como o 
id_utilizador no temrinal. Isto mantém a lógica da fase 2.

4. Notas durante a execução do programa:

4.1. Aguardar: A comunicação entre o programa python e o zookeeper pode levar alguns segundos, no cliente
existe um print, sempre que a head e a tail mudam. Caso encerre um servidor e queira fazer um comando
aguarde que apareça no cliente a mudança.

4.2. Logs: Existem logs no servidor, a mostrar os processos de replicação de dados, e o acesso à tail.
A mensagem "Sou a tail, propagação completa." é apresentada aos pedidos de leitura também mas isto 
acontece porque é o print default para quando o programa entra na tail.

