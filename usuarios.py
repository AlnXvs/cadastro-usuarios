import json
import os

ARQUIVO = "usuarios.json"


def carregar_usuarios():
    if not os.path.exists(ARQUIVO):
        return []
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_usuarios(usuarios):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(usuarios, f, indent=4, ensure_ascii=False)


def cadastrar_usuario(usuarios):
    nome = input("Nome: ").strip()
    idade = input("Idade: ").strip()

    if not nome or not idade:
        print("Dados inválidos.")
        return

    usuarios.append({"nome": nome, "idade": idade})
    salvar_usuarios(usuarios)
    print("Usuário cadastrado com sucesso!")


def listar_usuarios(usuarios):
    if not usuarios:
        print("Nenhum usuário cadastrado.")
        return

    print("\n--- USUÁRIOS CADASTRADOS ---")
    for i, u in enumerate(usuarios, start=1):
        print(f"{i} - {u['nome']} | {u['idade']} anos")


def remover_usuario(usuarios):
    if not usuarios:
        print("Nenhum usuário para remover.")
        return

    listar_usuarios(usuarios)

    try:
        indice = int(input("Número do usuário para remover: ")) - 1
        if 0 <= indice < len(usuarios):
            removido = usuarios.pop(indice)
            salvar_usuarios(usuarios)
            print(f"{removido['nome']} removido com sucesso!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Digite um número válido.")

