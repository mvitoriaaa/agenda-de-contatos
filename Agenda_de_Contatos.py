# Agenda de Contatos
# Aplicacao de terminal para salvar, editar, apagar e favoritar contatos.

# Lista que guarda todos os contatos.
# Cada contato e um dicionario: {"nome", "telefone", "email", "favorito"}
contatos = []


def mostrar_menu():
    """Mostra as opcoes disponiveis no aplicativo."""
    print("\n========= AGENDA DE CONTATOS =========")
    print("1 - Adicionar contato")
    print("2 - Listar todos os contatos")
    print("3 - Editar contato")
    print("4 - Marcar/desmarcar favorito")
    print("5 - Listar contatos favoritos")
    print("6 - Apagar contato")
    print("0 - Sair")
    print("======================================")


def adicionar_contato():
    """Cria um novo contato e adiciona na lista."""
    print("\n--- Adicionar contato ---")
    nome = input("Nome: ")
    telefone = input("Telefone: ")
    email = input("Email: ")

    favorito_resposta = input("Marcar como favorito? (s/n): ").strip().lower()
    favorito = favorito_resposta == "s"

    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "favorito": favorito,
    }
    contatos.append(contato)
    print(f"Contato '{nome}' adicionado com sucesso!")


def listar_contatos():
    """Mostra todos os contatos cadastrados."""
    print("\n--- Lista de contatos ---")

    if len(contatos) == 0:
        print("Nenhum contato cadastrado ainda.")
        return

    for indice, contato in enumerate(contatos):
        estrela = "*" if contato["favorito"] else " "
        print(f"[{indice}] {estrela} {contato['nome']}")
        print(f"      Telefone: {contato['telefone']}")
        print(f"      Email:    {contato['email']}")


def editar_contato():
    """Edita um contato existente escolhido pelo indice."""
    print("\n--- Editar contato ---")

    if len(contatos) == 0:
        print("Nenhum contato para editar.")
        return

    listar_contatos()
    indice = ler_indice("Digite o numero do contato que deseja editar: ")
    if indice is None:
        return

    contato = contatos[indice]
    print("Deixe em branco para manter o valor atual.")

    novo_nome = input(f"Nome ({contato['nome']}): ")
    if novo_nome != "":
        contato["nome"] = novo_nome

    novo_telefone = input(f"Telefone ({contato['telefone']}): ")
    if novo_telefone != "":
        contato["telefone"] = novo_telefone

    novo_email = input(f"Email ({contato['email']}): ")
    if novo_email != "":
        contato["email"] = novo_email

    print("Contato atualizado com sucesso!")


def alternar_favorito():
    """Marca ou desmarca um contato como favorito."""
    print("\n--- Favoritar contato ---")

    if len(contatos) == 0:
        print("Nenhum contato cadastrado.")
        return

    listar_contatos()
    indice = ler_indice("Digite o numero do contato: ")
    if indice is None:
        return

    contato = contatos[indice]
    contato["favorito"] = not contato["favorito"]

    if contato["favorito"]:
        print(f"'{contato['nome']}' foi marcado como favorito!")
    else:
        print(f"'{contato['nome']}' deixou de ser favorito.")


def listar_favoritos():
    """Mostra somente os contatos marcados como favoritos."""
    print("\n--- Contatos favoritos ---")

    favoritos = [c for c in contatos if c["favorito"]]

    if len(favoritos) == 0:
        print("Nenhum contato favorito ainda.")
        return

    for contato in favoritos:
        print(f"* {contato['nome']}")
        print(f"    Telefone: {contato['telefone']}")
        print(f"    Email:    {contato['email']}")


def apagar_contato():
    """Remove um contato da lista."""
    print("\n--- Apagar contato ---")

    if len(contatos) == 0:
        print("Nenhum contato para apagar.")
        return

    listar_contatos()
    indice = ler_indice("Digite o numero do contato que deseja apagar: ")
    if indice is None:
        return

    contato_removido = contatos.pop(indice)
    print(f"Contato '{contato_removido['nome']}' apagado com sucesso!")


def ler_indice(mensagem):
    """Le um numero do usuario e valida se existe um contato nesse indice.
    Retorna o indice valido ou None se for invalido."""
    entrada = input(mensagem)

    if not entrada.isdigit():
        print("Valor invalido. Digite apenas numeros.")
        return None

    indice = int(entrada)
    if indice < 0 or indice >= len(contatos):
        print("Nao existe contato com esse numero.")
        return None

    return indice


def main():
    """Laco principal que mantem o aplicativo rodando."""
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            adicionar_contato()
        elif opcao == "2":
            listar_contatos()
        elif opcao == "3":
            editar_contato()
        elif opcao == "4":
            alternar_favorito()
        elif opcao == "5":
            listar_favoritos()
        elif opcao == "6":
            apagar_contato()
        elif opcao == "0":
            print("Saindo da agenda.")
            break
        else:
            print("Opcao invalida. Tente novamente.")


# Ponto de entrada do programa
if __name__ == "__main__":
    main()
