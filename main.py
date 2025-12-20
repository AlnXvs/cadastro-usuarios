from usuarios import cadastrar_usuario, listar_usuarios, remover_usuario

def menu():
    print("\n=== MENU ===")
    print("1 - Cadastrar usuário")
    print("2 - Listar usuários")
    print("3 - Remover usuário")
    print("0 - Sair")


while True:
    menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_usuario()

    elif opcao == "2":
        listar_usuarios()

    elif opcao == "3":
        remover_usuario()

    elif opcao == "0":
        print("Saindo do sistema...")
        break

    else:
        print("Opção inválida.")
