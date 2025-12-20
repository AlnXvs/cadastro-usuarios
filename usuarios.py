usuarios = []

def cadastrar_usuario():
    nome = input("Digite o nome do usuário: ")
    idade = input("Digite a idade do usuário: ")

    usuario = {
        "nome": nome,
        "idade": idade
    }

    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso!")


def listar_usuarios():
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
        return

    print("\n--- USUÁRIOS CADASTRADOS ---")
    for i, usuario in enumerate(usuarios, start=1):
        print(f"{i} - Nome: {usuario['nome']} | Idade: {usuario['idade']}")
def remover_usuario():
    if len(usuarios) == 0:
        print("Nenhum usuário para remover.")
        return

    listar_usuarios()

    try:
        indice = int(input("Digite o número do usuário para remover: "))
        indice -= 1

        if 0 <= indice < len(usuarios):
            removido = usuarios.pop(indice)
            print(f"Usuário {removido['nome']} removido com sucesso!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")
