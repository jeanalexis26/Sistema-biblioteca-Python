from livro import Livro
from Biblioteca import Biblioteca
biblioteca = Biblioteca()

while True:
    print("\n===== BIBLIOTECA =====")
    print("1. Adicionar livro")
    print("2. Listar livros")
    print("3. Buscar por título")
    print("4. Buscar por autor")
    print("5. Remover livro")
    print("0. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))
        categoria = input("Categoria: ")

        livro = Livro(titulo, autor, ano, categoria)
        biblioteca.adicionar_livro(livro)

        print("Livro cadastrado com sucesso!")

    elif opcao == "2":
        livros = biblioteca.listar_livros()

        if len(livros) == 0:
            print("Nenhum livro cadastrado.")
        else:
            print("\n--- Lista de Livros ---")
            for livro in livros:
                print(livro)

    elif opcao == "3":
        titulo = input("Digite o título: ")

        livro = biblioteca.buscar_por_titulo(titulo)

        if livro:
            print(livro)
        else:
            print("Livro não encontrado.")

    elif opcao == "4":
        autor = input("Digite o autor: ")

        livros = biblioteca.buscar_por_autor(autor)

        if livros:
            for livro in livros:
                print(livro)
        else:
            print("Nenhum livro encontrado.")

    elif opcao == "5":
        titulo = input("Digite o título do livro: ")

        if biblioteca.remover_livro(titulo):
            print("Livro removido com sucesso!")
        else:
            print("Livro não encontrado.")

    elif opcao == "0":
        print("Encerrando sistema...")
        break

    else:
        print("Opção inválida!")
