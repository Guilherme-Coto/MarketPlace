Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

Como executar o prorama:

Vamos considerar que estamos na pasta raiz do projeto "Market Place"

1. Abrir um terminal e executar o seguinte comando para abrir o servidor
    python -m servidor.main <porto>
2. Abrir um outro terminal e executar o seguinte comando para abrir o cliente
    python -m cliente.main <porto>

---------------------------------------
Modificações dos códigos de resposta:
---------------------------------------

--------------------

-Lista Categorias:
--- Enunciado: [20200, [<lista_categorias_ordenadas>], [<lista_produtos_ordenadas]]
--- Nossa versão: [20200, [<lista_categorias_ordenadas>]]

Justificação: A lista de produtos é passada mas devido aos métodos existentes na objeto Categorias
não existe a necessidade de passar a lista dos produtos, para além que acrescentaria código do lado 
do servidor.

--------------------

-Lista Produtos:
--- Enunciado: [20500, [<lista_categorias_ordenadas>], [<lista_produtos_ordenadas]]
--- Nossa versão: [20500, [<lista_produtos_ordenadas>], <quantidade_total_produtos>]

Justificação: A lista de categorias é passada mas à semelhança da resposta anterior ela não é usada
devido à existência de funções no objeto produtos que permitem obter as categorias. Para evitar repetição de código
passamos a quantidade total de produtos existentes que era calculada previamente pela loja.

---------------------

-Aumenta Stock Produto:
--- Enunciado: [20600, [<produto>]]
--- Nossa versão: [20600, [<produto>], <quantidade_aumentada>]

Justificação: A resposta do enunciado não indica a quantidade aumentada, e para obter essa informação
teria de manter no cliente a quantidade que pedi o que faria haver validações para identificar o comando
e outras coisas.

--------------------

-Atualiza Preço Produto:
--- Enunciado: [20700, [<produto>]]
--- Nossa versão: [20700, [<produto>], <preço_atualizado>]

Justificação: A resposta do enunciado não indica o preço atualzado e como no comando anterior
só guardando a informação no cliente antes de enviar conseguiriamos ter acesso a esta informação.

--------------------

-Adiciona Produto Carrinho
--- Enunciado: [21000, [<produto>]]
--- Nossa versão: [21000, [<nome_produto>]]

Justificação: A alteração aqui é simples, em vez de passar o objeto produto, passamos apenas o nome
do produto, uma vez que essa é a única informação passada ao utilizador e a nossa loja já só retornava
o nome do produto adicionado.

--------------------

-Remove Produto Carrinho
--- Enunciado: [21100, [<produto>]]
--- Nossa versão: [21100, [<nome_produto>]]

Justificação: A Justificação é a mesma que a do adiciona produto carrinho, a única informação
que interessa ao cliente é o nome do produto.

--------------------

-Lista Carrinho
--- Enunciado: [21200, [<lista_categorias>], [lista_produtos]]
--- Nossa versão: [21200, [<carrinho>], <numero_total_produtos>, <quantidade_total_produtos>, <preco_total_carrinho>]

Justificação: A nossa loja faz os cálculos todos do número total de produtos, a quantidade total e o preço dos
mesmos que estão no carrinho. Também passamos o carrinho do cliente que já tem strings formatadas, caso 
utilizemos a versão do enunciado iriamos ter de fazer todos estes cálculos manualmente no cliente.

--------------------

-Checkout Encomendas:
--- Enunciado: [21200, [<encomenda>]]
--- Nossa versão: [21200, []]

Justificação: A nossa loja não retorna a encomenda uma vez que o output é apenas uma mensagem de 
sucesso.

--------------------

Coisas a perguntar à stora:
1-ID PERFIL E ID UTILIZADOR ERROS
2-PEDIDO NAO E LISTA
3-ARGUMENTOS_NAO_SAO_LISTA
4-TIMEOUT
5-ARGUMENTO_OBRIGATORIO_EM_FALTA
6-ERRO_INTERNO_SERVIDOR
7-Prioridades de erros