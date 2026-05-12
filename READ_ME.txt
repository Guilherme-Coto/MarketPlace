Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

-------------------------
Como executar o prorama:
-------------------------

Vamos considerar que estamos na pasta raiz do projeto "Market Place"

1. Abrir um terminal e executar o seguinte comando para abrir o servidor
    python -m servidor.main <endereço_ip> <porto>
2. Abrir um outro terminal e executar o seguinte comando para abrir o cliente
    python -m cliente.main <porto> <id_perfil> <id_utilizador>
    Sendo que o id_perfil só pode ser igual a:
        0 (cliente anónimo)
        1 (cliente registado)
        2 (funcionário)
        3 (administrador)
        
---------------------------------------
Modificações dos códigos de resposta:
---------------------------------------

1. Lista Categorias:
    Enunciado: [20200, [<lista_categorias_ordenadas>], [<lista_produtos_ordenadas]]
    Nossa versão: [20200, [<lista_categorias_ordenadas>]]

    Justificação: A lista de produtos é passada mas devido aos métodos existentes na objeto Categorias
    não existe a necessidade de passar a lista dos produtos, para além que acrescentaria código do lado 
    do servidor.


2. Lista Produtos:
    Enunciado: [20500, [<lista_categorias_ordenadas>], [<lista_produtos_ordenadas]]
    Nossa versão: [20500, [<lista_produtos_ordenadas>], <quantidade_total_produtos>]

    Justificação: A lista de categorias é passada mas à semelhança da resposta anterior ela não é usada
    devido à existência de funções no objeto produtos que permitem obter as categorias. Para evitar repetição de código
    passamos a quantidade total de produtos existentes que era calculada previamente pela loja.

3. Aumenta Stock Produto:
    Enunciado: [20600, [<produto>]]
    Nossa versão: [20600, [<produto>], <quantidade_aumentada>]

    Justificação: A resposta do enunciado não indica a quantidade aumentada, e para obter essa informação
    teria de manter no cliente a quantidade que pedi o que faria haver validações para identificar o comando
    e outras coisas.

4. Atualiza Preço Produto:
    Enunciado: [20700, [<produto>]]
    Nossa versão: [20700, [<produto>], <preço_atualizado>]

    Justificação: A resposta do enunciado não indica o preço atualzado e como no comando anterior
    só guardando a informação no cliente antes de enviar conseguiriamos ter acesso a esta informação.

5. Adiciona Produto Carrinho
    Enunciado: [21000, [<produto>]]
    Nossa versão: [21000, [<nome_produto>]]

    Justificação: A alteração aqui é simples, em vez de passar o objeto produto, passamos apenas o nome
    do produto, uma vez que essa é a única informação passada ao utilizador e a nossa loja já só retornava
    o nome do produto adicionado.

6. Remove Produto Carrinho
    Enunciado: [21100, [<produto>]]
    Nossa versão: [21100, [<nome_produto>]]

    Justificação: A Justificação é a mesma que a do adiciona produto carrinho, a única informação
    que interessa ao cliente é o nome do produto.

7. Lista Carrinho
    Enunciado: [21200, [<lista_categorias>], [lista_produtos]]
    Nossa versão: [21200, [<carrinho>], <numero_total_produtos>, <quantidade_total_produtos>, <preco_total_carrinho>]

    Justificação: A nossa loja faz os cálculos todos do número total de produtos, a quantidade total e o preço dos
    mesmos que estão no carrinho. Também passamos o carrinho do cliente que já tem strings formatadas, caso 
    utilizemos a versão do enunciado iriamos ter de fazer todos estes cálculos manualmente no cliente.

8. Checkout Encomendas:
    Enunciado: [21200, [<encomenda>]]
    Nossa versão: [21200, []]

    Justificação: A nossa loja não retorna a encomenda uma vez que o output é apenas uma mensagem de 
    sucesso.

---------------------------------
      Testes que executamos     
---------------------------------

1. Ambiente de testes

Vamos começar por descrever o nosso ambiente de testes, uma máquina linux
com cinco terminais abertos, em que um corre o servidor e os restantes correm
cada um dos perfis possíveis de utilizadores. Para conseguirmos testar esta 
aplicação criamos logo os quatro clientes de cada perfil.
Existem quatro clientes já criados, com as seguintes informações:

anonimo = Cliente("Anonimo", "anonimo@gmail.com", "123", 0) -> id_utilizador = 1
cliente = Cliente("Registado", "registado@gmail.com", "123", 1) id_utilizador = 2
funcionario = Cliente("Funcionário", "funcionario@gmail.com", "123", 2) id_utilizador = 3
administrador = Cliente("Administrador", "administrador@gmail.com", "123", 3) id_utilizador = 4

Esta função pode ser encontrada na loja.py com o nome "insere_clientes_iniciais".

2. Arranque do programa

Considerando que esteja na raiz do programa, vai abrir cinco terminais e cada um
com os respetivos comandos:

Terminal Servidor:
python -m servidor.main 8000

Terminal Cliente Anónimo
python -m cliente.main 8000 0 1 

Terminal Cliente Registado
python -m cliente.main 8000 1 2

Terminal Funcionário
python -m cliente.main 8000 2 3

Terminal Administrador
python -m cliente.main 8000 3 4

3. Testes da aplicação - Comandos

3.1. Criar Categoria
    3.1.1. Com um administrador
        Comando: CRIA_CATEGORIA Frutas 
        Resultado: ClIENTE>: Categoria Frutas criada com sucesso. 
    3.1.2. Com um perfil sem autorização(ex: Cliente Registado)
        Comando: CRIA_CATEGORIA Legumes
        Resultado: ClIENTE>: Operação não autorizada.

3.2. Criar Produto
    3.2.1. Com um administrador
        Comando: CRIA_PRODUTO Abacate Frutas 1.99 100
        Resultado: ClIENTE>: Produto Abacate criado com sucesso.
    3.2.2. Com funcionário
        Comando: CRIA_PRODUTO Morangos Frutas 3.99 350
        Resultado: ClIENTE>: Produto Morangos criado com sucesso.

3.3. Listar Categorias 
    3.3.1. Com um perfil qualquer(Ex: Cliente Registado)
        Comando: LISTA_CATEGORIAS
        Resultado: ClIENTE>: 
        Total Categorias: 1 
        Total Produtos: 2

        1 - Frutas (2 produtos);

3.4. Lista Produtos
    3.4.1. Com um pefil qualquer(Ex: Cliente Registado)
        Comando: LISTA_PRODUTOS
        Resultado:ClIENTE>: 
        Total Produtos: 2
        Total Quantidade: 450

        1 - Abacate (Frutas, 1.99 euros, 100 unidades);
        2 - Morangos (Frutas, 3.99 euros, 350 unidades);

3.5. Remover Categoria

Para a remoção de uma categoria vamos criar com o administrador uma categoria:
Comando: CRIA_CATEGORIA Legumes
Resposta: ClIENTE>: Categoria Legumes criada com sucesso.

    3.5.1. Com um perfil não autorizado(Ex: Funcionário)
        Comando: REMOVE_CATEGORIA Legumes
        Resultado: ClIENTE>: Operação não autorizada.
    3.5.2. Com um administrador
        Comando: REMOVE_CATEGORIA Legumes
        Resultado: ClIENTE>: Categoria Legumes removida com sucesso.

Vamos voltar a criar a categoria com o administrador para termos duas categorias no
servidor.
Comando: CRIA_CATEGORIA Legumes
Resposta: ClIENTE>: Categoria Legumes criada com sucesso.

3.6. Aumenta Stock Produto

Para aumentar o stock vamos criar um novo produto no servidor. Note que este 
produto tem 600 unidades em stock.

Comando: CRIA_PRODUTO Alface Legumes 1.59 600
ClIENTE>: Produto Alface criado com sucesso.

    3.6.1. Com um perfil não autorizado(Ex: Cliente Registado)
        Comando: AUMENTA_STOCK_PRODUTO Alface 150
        Resposta: ClIENTE>: Operação não autorizada.
    3.6.2. Com um perfil autorizado(Ex: Funcionário)
        Comando: AUMENTA_STOCK_PRODUTO Alface 150
        Resposta: ClIENTE>: Stock do produto Alface aumentado em 150 unidades com sucesso.

3.7. Atualiza Preço Produto
    3.7.1. Com um perfil não autorizado(Ex: Cliente Registado)
        Comando: ATUALIZA_PRECO_PRODUTO Alface 1.79
        Resposta: ClIENTE>: Operação não autorizada.
    3.7.2. Com um perfil autorizado(Ex: Funcionário)
        Comando: ATUALIZA_PRECO_PRODUTO Alface 1.79
        Resposta: ClIENTE>: O preço do produto Alface foi atualizado para 1.79 com sucesso.

3.8. Criar Cliente
    3.8.1. Com um perfil anónimo:
        Comando: CRIA_CLIENTE clientexpto clientexpto@gmail.com 123 
        Resposta: ClIENTE>: Cliente criado com sucesso com identificador único 5
    3.8.2. Com um perfil não autorizado(Ex: Cliente Registado)
        Comando: CRIA_CLIENTE clientexpto2 clientexpto2@gmail.com 123 
        Resposta: Operação não autorizada.

3.9. Lista Clientes
    3.9.1. Com um perfil autorizado: 
        Comando: LISTA_CLIENTES
        Resposta: ClIENTE>: Total Clientes: 5

        1 - Anonimo (anonimo@gmail.com);
        2 - Registado (registado@gmail.com);
        3 - Funcionário (funcionario@gmail.com);
        4 - Administrador (administrador@gmail.com);
        5 - Clientexpto (clientexpto@gmail.com);
    3.9.2. Com um perfil não autorizado:
        Comando: LISTA_CLIENTES
        Resposta: ClIENTE>: Operação não autorizada.

3.10. Adicionar produto ao carrinho
    3.10.1. Com o cliente registado: 
        Comando: ADICIONA_PRODUTO_CARRINHO Abacate 50
        Resposta: Produto Abacate adicionado com sucesso ao carrinho.
    3.10.2. Com um perfil não autorizado(Ex: Administrador):
        Comando: ADICIONA_PRODUTO_CARRINHO Alface 50
        Resposta: ClIENTE>: Operação não autorizada.

3.11. Remover produto ao carrinho

Vamos adicionar um segundo produto ao carrinho do cliente registado que 
atualmente tem 50 unidades de abacate.
Comando: ADICIONA_PRODUTO_CARRINHO Morangos 100 
Resposta: ClIENTE>: Produto Morangos adicionado com sucesso ao carrinho.

    3.11.1.  Com o cliente registado: 
        Comando: REMOVE_PRODUTO_CARRINHO Morangos
        Resposta: ClIENTE>: Produto Morangos removido com sucesso do carrinho de compras.
    3.11.2. Com um perfil não autorizado: Não faz sentido, uma vez que os restantes não tem 
    um carrinho associado, vai dar operação não autorizada.
        Comando: REMOVE_PRODUTO_CARRINHO Morangos
        Resposta: ClIENTE>: Operação não autorizada.

3.12. Lista Carrinho

Vamos adicionar um segundo produto, agora para se manter no carrinho.
Comando: ADICIONA_PRODUTO_CARRINHO Alface 250
Resposta: ClIENTE>: Produto Alface adicionado com sucesso ao carrinho.

    3.12.1. Com o cliente registado:
        Comando: LISTA_CARRINHO
        Resposta: ClIENTE>: Total Produtos: 2
        Total Quantidade; 300
        Total Preço: 547.00 euros

        1 - Abacate (1-Frutas, 1.99 euros, 50 unidades);
        3 - Alface (2-Legumes, 1.79 euros, 250 unidades);

    3.12.2. Com um perfil não autorizado: 
        Comando: LISTA_CARRINHO
        Resposta: ClIENTE>: Operação não autorizada.

3.13. Checkout Carrinho
    3.13.1. Com o cliente registado:
        Comando: CHECKOUT_CARRINHO
        Resposta: ClIENTE>: Checkout de carrinho de compras efetuado com sucesso. Encomenda criada com sucesso a partir do carrinho.
    3.13.2. Com um perfil não autorizado: 
        Comando: CHECKOUT_CARRINHO
        Resposta: ClIENTE>: Operação não autorizada.

3.14. Lista Encomendas
    3.14.1. Com um perfil autenticado(Ex: Administrador)
        Comando: LISTA_ENCOMENDAS 2
        Resposta: ClIENTE>: 
        Cliente: Registado registado@gmail.com
        Total Encomendas: 1
        Total Produtos: 2
        Total Preço: 547.0
        Categoria Top: Legumes

        ID Encomenda: 1
        Data Encomenda: 2026-03-28 20:15:39
        Total Produtos: 2
        Total Quantidade: 300
        Total Preço: 547.00 euros

        1 - Abacate (Frutas, 1.99 euros, 50 unidades);
        3 - Alface (Legumes, 1.79 euros, 250 unidades);
    3.14.2. Com o cliente anónimo
        Comando: LISTA_ENCOMENDAS 2
        Resultado: ClIENTE>: Utilizador não autenticado. 

3.15. Estado final dos testes 

Depois de todos estes testes o estado final do sistema foi o seguinte:

Comando: LISTA_CATEGORIAS
Resultado: ClIENTE>: 
Total Categorias: 2 
Total Produtos: 3

1 - Frutas (2 produtos);
2 - Legumes (1 produtos);
Comando: LISTA_PRODUTOS
Resultado:
ClIENTE>: 
Total Produtos: 3
Total Quantidade: 900

1 - Abacate (Frutas, 1.99 euros, 50 unidades);
2 - Morangos (Frutas, 3.99 euros, 350 unidades);
3 - Alface (Legumes, 1.79 euros, 500 unidades);
Comando: LISTA_CLIENTES
Resultado: 
ClIENTE>: Total Clientes: 5

1 - Anonimo (anonimo@gmail.com);
2 - Registado (registado@gmail.com);
3 - Funcionário (funcionario@gmail.com);
4 - Administrador (administrador@gmail.com);
5 - Clientexpto (clientexpto@gmail.com);

4. Testes da aplicação - Erros

NOTA: Aqui estão apenas descritos os erros mais gerais e que podem exigir mais que um passo intuitivo
para lançar, para além destes existem mais erros implementados para lidar com outras exceções tal como
foi indicado no enunciado.

4.1. Número de argumentos não correspondente
    Comando: CRIA_CATEGORIA
    Resposta: ClIENTE>: Número de argumentos inválido. Esperado 1, recebido 0.

4.2. Comando inválido
    Comando: CRIAR_CATEGORIA
    Resposta: CLIENTE> O comando CRIAR_CATEGORIA não é conhecido.

4.3. Ligação Interrompida:
    Intruções:
    Ligue o terminal do servidor com o comando:
        python -m servidor.main 8000
    e ligue um cliente com o comando:
        python -m cliente.main 8000 3 4
    Após isso termine o programa do servidor, por exemplo com o Ctrl+C.
    Agora ao fazer:
    Comando: CRIA_CATEGORIA Frutas
    Resposta: CLIENTE> Ligação interrompida inesperadamente.

4.4. Argumento fora do intervalo:
    Instruções:
    Supondo que exista já uma categoria frutas criada com:
        Comando: CRIA_CATEGORIA Frutas
        Resposta: ClIENTE>: Categoria Frutas criada com sucesso.
    Agora ao fazer a criação de um produto com o preço negativo:
        Comando: CRIA_PRODUTO Abacate Frutas -1.99 500
        Resposta: ClIENTE>: Preço inválido. Deve ser maior que zero.

4.5. Id do perfil inválido
    Instruções
    Abra um terminal servidor com:
        python -m servidor.main 8000
    Agora lembramos que a estrutura do cliente é:
        python -m cliente.main <porto> <id_perfil> <id_utilizador>
    Logo se fizermos:
        python -m cliente.main 8000 4 1
    O programa imprime: 
        CLIENTE> O id 4 de perfil não é válido.

4.6. Erros de Serialização e Desserialização
    Explicação: Fazer com que este erro apareça via terminal é muito complicado
    nós testamos este erro fazendo uma serialização de uma função e geramos esse erro.
    Para fazer a desserialização basta tentar fazer a desserialização de algo que não sejam
    bytes.

4.7. Erro do pedido não ser uma lista
    Explicação: Se o parâmetro da mensagem do objeto não for uma lista, por exemplo for um número,
    o servidor retorna o erro do objeto do pedido não ser uma lista. A maneira de testar isto na prática
    é alterar no 
        stub.py 
    na função
        envia()
    a linha de código
        mensagem = [codigo, partes_mensagem[1:], self.id_perfil, self.id_utilizador]
    por
        mensagem = 7

4.8. ID de Utilizador inválido
    Instruções: 
    Abra um terminal servidor com:
        python -m servidor.main 8000
    Agora lembramos que a estrutura do cliente é:
        python -m cliente.main <porto> <id_perfil> <id_utilizador>
    Logo se fizermos:
        python -m cliente.main 8000 1 20
    E agora tentarmos fazer um comando:
        LISTA_CATEGORIAS
    O programa vai imprimir: 
        CLIENTE> O id 20 não consta nos registos dos nossos clientes.

5. Comandos do Servidor:

    5.1. Reset
        Explicação: No terminal servidor ao escrever "reset" a loja vai ser reniciada para o seu estado
        inicial, ou seja sem categorias e produtos. Os quatro clientes iniciados mantêm-se.
    5.2. Exit
        Explicação: No terminal do servidor ao escrever "exit", o programa servidor vai fechar.        except:



PERGUNTAR AO STOR:

import pickle no Servidor
onde fica os root.pem
o zookeper é suposto ter ip fixo