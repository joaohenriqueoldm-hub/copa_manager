from utils import ler_inteiro

# AUXILIARES


def buscar_selecao_por_id(selecoes, id_busca):

    for selecao in selecoes:
        if selecao["id"] == id_busca:
            return selecao

    return None


def proximo_id_jogador(jogadores):

    if len(jogadores) == 0:
        return 1

    maior = jogadores[0]["id"]

    for jogador in jogadores:

        if jogador["id"] > maior:
            maior = jogador["id"]

    return maior + 1


# CADASTRAR


def cadastrar_jogador(jogadores, selecoes):

    print("\n=== Seleções Cadastradas ===")

    for s in selecoes:
        print(f'{s["id"]} - {s["nome"]}')

    selecao_id = ler_inteiro("ID da seleção: ")

    selecao = buscar_selecao_por_id(selecoes, selecao_id)

    if selecao is None:
        print("Seleção não encontrada.")
        return

    nome = input("Nome do jogador: ")
    posicao = input("Posição: ")
    idade = ler_inteiro("Idade: ")
    gols = ler_inteiro("Gols: ")

    jogador = {
        "id": proximo_id_jogador(jogadores),
        "nome": nome,
        "selecao_id": selecao_id,
        "posicao": posicao,
        "idade": idade,
        "gols": gols
    }

    jogadores.append(jogador)

    print("\nJogador cadastrado com sucesso!")


# LISTAR


def listar_jogadores(jogadores, selecoes):

    if len(jogadores) == 0:
        print("Nenhum jogador cadastrado.")
        return

    for jogador in jogadores:

        selecao = buscar_selecao_por_id(
            selecoes,
            jogador["selecao_id"]
        )

        print("-" * 35)
        print("ID:", jogador["id"])
        print("Nome:", jogador["nome"])
        print("Seleção:", selecao["nome"])
        print("Posição:", jogador["posicao"])
        print("Idade:", jogador["idade"])
        print("Gols:", jogador["gols"])


# FILTRAR


def filtrar_por_posicao(jogadores, selecoes):

    posicao = input("Posição: ").lower()

    encontrados = []

    for jogador in jogadores:

        if jogador["posicao"].lower() == posicao:
            encontrados.append(jogador)

    listar_jogadores(encontrados, selecoes)


def filtrar_por_idade(jogadores, selecoes):

    minimo = ler_inteiro("Idade mínima: ")
    maximo = ler_inteiro("Idade máxima: ")

    resultado = []

    for jogador in jogadores:

        if minimo <= jogador["idade"] <= maximo:
            resultado.append(jogador)

    listar_jogadores(resultado, selecoes)


def filtrar_por_selecao(jogadores, selecoes):

    texto = input("Parte do nome da seleção: ").lower()

    resultado = []

    for jogador in jogadores:

        selecao = buscar_selecao_por_id(
            selecoes,
            jogador["selecao_id"]
        )

        if texto in selecao["nome"].lower():
            resultado.append(jogador)

    listar_jogadores(resultado, selecoes)


# ORDENAR


def ordenar_jogadores(jogadores, selecoes):

    print("1 - Nome")
    print("2 - Idade")
    print("3 - Gols")

    op = input("Escolha: ")

    ordem = input("ASC ou DESC: ").upper()

    reverse = ordem == "DESC"

    if op == "1":

        lista = sorted(
            jogadores,
            key=lambda x: x["nome"],
            reverse=reverse
        )

    elif op == "2":

        lista = sorted(
            jogadores,
            key=lambda x: x["idade"],
            reverse=reverse
        )

    elif op == "3":

        lista = sorted(
            jogadores,
            key=lambda x: x["gols"],
            reverse=reverse
        )

    else:
        print("Opção inválida.")
        return

    listar_jogadores(lista, selecoes)


# MAP


def nomes_dos_jogadores(jogadores):

    nomes = []

    for jogador in jogadores:
        nomes.append(jogador["nome"])

    return nomes


# FILTER


def atacantes_com_mais_de(jogadores, gols):

    resultado = []

    for jogador in jogadores:

        if jogador["posicao"].lower() == "atacante":

            if jogador["gols"] > gols:
                resultado.append(jogador)

    return resultado


# REDUCE


def total_gols_da_selecao(jogadores, selecao_id):

    total = 0

    for jogador in jogadores:

        if jogador["selecao_id"] == selecao_id:
            total += jogador["gols"]

    return total


def media_idade_da_selecao(jogadores, selecao_id):

    soma = 0
    quantidade = 0

    for jogador in jogadores:

        if jogador["selecao_id"] == selecao_id:

            soma += jogador["idade"]
            quantidade += 1

    if quantidade == 0:
        return 0

    return soma / quantidade


def mostrar_artilheiro(jogadores, selecoes):

    if len(jogadores) == 0:
        print("Nenhum jogador cadastrado.")
        return

    maior = jogadores[0]

    for jogador in jogadores:

        if jogador["gols"] > maior["gols"]:
            maior = jogador

    selecao = buscar_selecao_por_id(
        selecoes,
        maior["selecao_id"]
    )

    print("\n=== ARTILHEIRO ===")
    print(maior["nome"])
    print("Seleção:", selecao["nome"])
    print("Gols:", maior["gols"])