from usuarios import (
    carregar_usuarios,
    cadastrar_usuario,
    listar_usuarios,
    remover_usuario
)


def menu():
    print("\n1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Remover usuário")
    print("0 - Sair")


def main():
    usuarios = carregar_usuarios()

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_usuario(usuarios)
        elif opcao == "2":
            listar_usuarios(usuarios)
        elif opcao == "3":
            remover_usuario(usuarios)
        elif opcao == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()

