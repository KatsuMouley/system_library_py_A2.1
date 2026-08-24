"""
Sistema de Gerenciamento de Biblioteca
========================================
Disciplina: Tópicos Especiais de Software
Atividade: Sistema de Gerenciamento de Biblioteca

Conceitos aplicados:
- Orientação a Objetos (classe Livro com atributos e métodos)
- Lista para armazenar os objetos Livro
- Dicionário para representar os dados de cada livro
- Entrada e saída de dados (input/print)
- Tratamento de exceções (try/except)
- Estruturas de repetição e decisão
- Menu interativo
"""


class Livro:
    """Representa um livro da biblioteca."""

    def __init__(self, codigo: int, titulo: str, autor: str, ano: int):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.status = "Disponível"  # ou "Emprestado"

    def emprestar(self):
        """Realiza o empréstimo do livro, se ele estiver disponível."""
        if self.status == "Emprestado":
            # Exceção customizada para impedir empréstimo duplicado
            raise Exception(f"O livro '{self.titulo}' já está emprestado.")
        self.status = "Emprestado"
        print(f"Empréstimo realizado com sucesso: '{self.titulo}'.")

    def devolver(self):
        """Realiza a devolução do livro, se ele estiver emprestado."""
        if self.status == "Disponível":
            raise Exception(f"O livro '{self.titulo}' não está emprestado.")
        self.status = "Disponível"
        print(f"Devolução realizada com sucesso: '{self.titulo}'.")

    def exibir_dados(self):
        """Imprime os dados do livro de forma organizada."""
        dados = self.to_dict()
        print("-" * 40)
        print(f"Código : {dados['codigo']}")
        print(f"Título : {dados['titulo']}")
        print(f"Autor  : {dados['autor']}")
        print(f"Ano    : {dados['ano']}")
        print(f"Status : {dados['status']}")
        print("-" * 40)

    def to_dict(self) -> dict:
        """Retorna os dados do livro organizados em um dicionário."""
        return {
            "codigo": self.codigo,
            "titulo": self.titulo,
            "autor": self.autor,
            "ano": self.ano,
            "status": self.status,
        }


# Lista que armazena todos os objetos Livro cadastrados
biblioteca = []


def buscar_livro(codigo: int) -> Livro:
    """
    Procura um livro na lista pelo código.
    Levanta uma exceção caso o livro não seja encontrado.
    """
    for livro in biblioteca:
        if livro.codigo == codigo:
            return livro
    raise Exception(f"Nenhum livro encontrado com o código {codigo}.")


def ler_codigo_int(mensagem: str) -> int:
    """
    Solicita um código numérico ao usuário e trata entradas inválidas.
    """
    try:
        return int(input(mensagem))
    except ValueError:
        raise ValueError("Código inválido. Digite apenas números.")


def cadastrar_livro():
    """Cadastra um novo livro na biblioteca."""
    print("\n--- CADASTRAR LIVRO ---")
    try:
        codigo = ler_codigo_int("Digite o código do livro: ")

        # Impede cadastro de código duplicado
        for livro in biblioteca:
            if livro.codigo == codigo:
                print(f"Já existe um livro cadastrado com o código {codigo}.")
                return

        titulo = input("Digite o título: ").strip()
        autor = input("Digite o autor: ").strip()

        try:
            ano = int(input("Digite o ano de publicação: "))
        except ValueError:
            print("Ano inválido. Cadastro cancelado.")
            return

        novo_livro = Livro(codigo, titulo, autor, ano)
        biblioteca.append(novo_livro)
        print(f"Livro '{titulo}' cadastrado com sucesso!")

    except ValueError as erro:
        print(erro)


def consultar_livro():
    """Consulta um livro específico pelo código."""
    print("\n--- CONSULTAR LIVRO ---")
    try:
        codigo = ler_codigo_int("Digite o código do livro: ")
        livro = buscar_livro(codigo)
        livro.exibir_dados()
    except (ValueError, Exception) as erro:
        print(erro)


def listar_livros():
    """Lista todos os livros cadastrados na biblioteca."""
    print("\n--- LISTA DE LIVROS ---")
    if not biblioteca:
        print("Nenhum livro cadastrado.")
        return

    for livro in biblioteca:
        livro.exibir_dados()


def realizar_emprestimo():
    """Realiza o empréstimo de um livro."""
    print("\n--- REALIZAR EMPRÉSTIMO ---")
    try:
        codigo = ler_codigo_int("Digite o código do livro: ")
        livro = buscar_livro(codigo)
        livro.emprestar()
    except (ValueError, Exception) as erro:
        print(erro)


def realizar_devolucao():
    """Realiza a devolução de um livro."""
    print("\n--- REALIZAR DEVOLUÇÃO ---")
    try:
        codigo = ler_codigo_int("Digite o código do livro: ")
        livro = buscar_livro(codigo)
        livro.devolver()
    except (ValueError, Exception) as erro:
        print(erro)


def excluir_livro():
    """Remove um livro da biblioteca pelo código."""
    print("\n--- EXCLUIR LIVRO ---")
    try:
        codigo = ler_codigo_int("Digite o código do livro: ")
        livro = buscar_livro(codigo)
        biblioteca.remove(livro)
        print(f"Livro '{livro.titulo}' excluído com sucesso.")
    except (ValueError, Exception) as erro:
        print(erro)


def exibir_menu():
    """Exibe o menu principal do sistema."""
    print("\n===== SISTEMA DE GERENCIAMENTO DE BIBLIOTECA =====")
    print("1. Cadastrar livro")
    print("2. Consultar livro")
    print("3. Listar todos os livros")
    print("4. Realizar empréstimo")
    print("5. Realizar devolução")
    print("6. Excluir livro")
    print("7. Encerrar sistema")


def main():
    """Função principal: controla o loop do menu interativo."""
    while True:
        exibir_menu()

        try:
            opcao = int(input("Escolha uma opção: "))
        except ValueError:
            print("Opção inválida. Digite um número entre 1 e 7.")
            continue

        if opcao == 1:
            cadastrar_livro()
        elif opcao == 2:
            consultar_livro()
        elif opcao == 3:
            listar_livros()
        elif opcao == 4:
            realizar_emprestimo()
        elif opcao == 5:
            realizar_devolucao()
        elif opcao == 6:
            excluir_livro()
        elif opcao == 7:
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Escolha um número entre 1 e 7.")


if __name__ == "__main__":
    main()