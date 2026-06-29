from utils import ler_inteiro


def proximo_id(selecoes):

    if len(selecoes) == 0:
        return 1

    maior = selecoes[0]["id"]

    for s in selecoes:

        if s["id"] > maior:
            maior = s["id"]

    return maior + 1


def cadastrar_selecao(selecoes):

    nome = input("Nome: ")
    conf = input("Confederação: ")
    grupo = input("Grupo: ")
    ranking = ler_inteiro("Ranking FIFA: ")
    titulos = ler_inteiro("Títulos: ")

    selecao = {
        "id": proximo_id(selecoes),
        "nome": nome,
        "confederacao": conf,
        "grupo": grupo,
        "ranking_fifa": ranking,
        "titulos": titulos
    }

    selecoes.append(selecao)

    print("Seleção cadastrada!")


def listar_selecoes(lista):

    if len(lista) == 0:
        print("Nenhuma seleção cadastrada.")
        return

    for s in lista:

        print("-" * 30)
        print("ID:", s["id"])
        print("Nome:", s["nome"])
        print("Confederação:", s["confederacao"])
        print("Grupo:", s["grupo"])
        print("Ranking:", s["ranking_fifa"])
        print("Títulos:", s["titulos"])


def buscar_por_nome(selecoes):

    termo = input("Digite parte do nome: ").lower()

    encontrados = []

    for s in selecoes:

        if termo in s["nome"].lower():
            encontrados.append(s)

    listar_selecoes(encontrados)


def ordenar_selecoes(selecoes):

    print("1 - Nome")
    print("2 - Ranking")
    print("3 - Títulos")

    opcao = input("Escolha: ")

    ordem = input("ASC ou DESC: ").upper()

    reverse = ordem == "DESC"

    if opcao == "1":
        lista = sorted(selecoes,
                       key=lambda x: x["nome"],
                       reverse=reverse)

    elif opcao == "2":
        lista = sorted(selecoes,
                       key=lambda x: x["ranking_fifa"],
                       reverse=reverse)

    elif opcao == "3":
        lista = sorted(selecoes,
                       key=lambda x: x["titulos"],
                       reverse=reverse)

    else:
        print("Opção inválida.")
        return

    listar_selecoes(lista)


def filtrar_selecoes(selecoes):

    print("1 - Grupo")
    print("2 - Confederação")

    op = input("Escolha: ")

    resultado = []

    if op == "1":

        grupo = input("Grupo: ").upper()

        for s in selecoes:

            if s["grupo"].upper() == grupo:
                resultado.append(s)

    elif op == "2":

        conf = input("Confederação: ").lower()

        for s in selecoes:

            if s["confederacao"].lower() == conf.lower():
                resultado.append(s)

    else:
        print("Opção inválida.")
        return

    listar_selecoes(resultado)