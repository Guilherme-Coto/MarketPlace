Aplicações distribuídas, grupo nº16 - Guilherme Coto, 64133 e Marta Afonso 64156

Como executar o prorama:

Vamos considerar que estamos na pasta raiz do projeto "Market Place"

1. Abrir um terminal e executar o seguinte comando para abrir o servidor
    python -m servidor.main <porto>
2. Abrir um outro terminal e executar o seguinte comando para abrir o cliente
    python -m cliente.main <porto>

Modificações dos códigos de resposta:

-Lista Categorias:
--- Enunciado: [20200, [<lista_categorias_ordenadas>], [<lista_produtos_ordenadas]]
--- Nossa versão: [20200, [<lista_categorias_ordenadas>]]

Justificação: A lista de produtos é passada mas devido aos métodos existentes na objeto Categorias
não existe a necessidade de passar a lista dos produtos, para além que acrescentaria código do lado 
do servidor.