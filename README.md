# Sistema de Gerenciamento de Biblioteca

Sistema em Python para gerenciar uma pequena biblioteca comunitária, desenvolvido como atividade da disciplina **Tópicos Especiais de Software**.

## Objetivo

Permitir o cadastro de livros, consultas, empréstimos e devoluções, aplicando os principais conceitos estudados na disciplina: orientação a objetos, listas, dicionários, entrada/saída de dados e tratamento de exceções.

## Funcionalidades

O sistema apresenta um menu interativo com as seguintes opções:

1. Cadastrar livro
2. Consultar livro
3. Listar todos os livros
4. Realizar empréstimo
5. Realizar devolução
6. Excluir livro
7. Encerrar sistema

## Conceitos aplicados

- **Orientação a Objetos**: classe `Livro` com atributos (código, título, autor, ano, status) e métodos (`emprestar()`, `devolver()`, `exibir_dados()`, `to_dict()`).
- **Lista**: a lista `biblioteca` armazena todos os objetos `Livro` cadastrados.
- **Dicionário**: `to_dict()` retorna os dados de cada livro organizados em um dicionário.
- **Entrada e saída de dados**: uso de `input()` e `print()`.
- **Tratamento de exceções**: código inválido, livro não encontrado e empréstimo de livro já emprestado.
- **Estruturas de repetição e decisão**: loop do menu e verificações de status/validade.

## Requisitos

- Python 3.6 ou superior (o código usa f-strings)
- Nenhuma dependência externa

## Como executar

```bash
python library.py
```

ou, no Windows, caso o comando `python` não esteja disponível no PATH:

```bash
py library.py
```

Em seguida, siga as instruções do menu exibido no terminal.

## Estrutura do projeto

```
.
├── library.py   # código-fonte do sistema
└── README.md    # este arquivo
```

## Observação

Os dados são armazenados apenas em memória (na lista `biblioteca`) durante a execução do programa. Ao encerrar o sistema, as informações não são persistidas em arquivo ou banco de dados.

## Autor

Vitor Luiz Santos Mougenot (Katsu Mouley)
