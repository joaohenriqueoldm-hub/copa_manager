from utils import ler_inteiro


# AUXILIAR


def proximo_id_partida(partidas):

    if len(partidas) == 0:
        return 1

    maior = partidas[0]["id"]

    for partida in partidas:

        if partida["id"] > maior:
            maior = partida["id"]

    return maior + 1


def buscar_selecao_por_id(selecoes, id_busca):

    for selecao in selecoes:

        if selecao["id"] == id_busca:
            return selecao

    return None


def cadastrar_partida(partidas, selecoes):

    print("\n=== Seleções ===")

    for selecao in selecoes:
        print(selecao["id"], "-", selecao["nome"])

    casa = ler_inteiro("\nID da seleção da casa: ")
    fora = ler_inteiro("ID da seleção visitante: ")

    if casa == fora:
        print("Uma seleção não pode jogar contra ela mesma.")
        return

    if buscar_selecao_por_id(selecoes, casa) is None:
        print("Seleção da casa não existe.")
        return

    if buscar_selecao_por_id(selecoes, fora) is None:
        print("Seleção visitante não existe.")
        return

    gols_casa = ler_inteiro("Gols da casa: ")
    gols_fora = ler_inteiro("Gols do visitante: ")

    fase = input("Fase: ")

    partida = {

        "id": proximo_id_partida(partidas),

        "selecao_casa_id": casa,

        "selecao_fora_id": fora,

        "gols_casa": gols_casa,

        "gols_fora": gols_fora,

        "fase": fase

    }

    partidas.append(partida)

    print("Partida cadastrada!")


def listar_partidas(partidas, selecoes):

    if len(partidas) == 0:
        print("Nenhuma partida cadastrada.")
        return

    print()

    for partida in partidas:

        casa = buscar_selecao_por_id(
            selecoes,
            partida["selecao_casa_id"]
        )

        fora = buscar_selecao_por_id(
            selecoes,
            partida["selecao_fora_id"]
        )

        print(
            casa["nome"],
            partida["gols_casa"],
            "x",
            partida["gols_fora"],
            fora["nome"],
            "-",
            partida["fase"]
        )


def calcular_estatisticas(selecao, partidas):

    pontos = 0

    saldo = 0

    gols_pro = 0

    for partida in partidas:

        if partida["selecao_casa_id"] == selecao["id"]:

            gols_pro += partida["gols_casa"]

            saldo += (
                partida["gols_casa"]
                - partida["gols_fora"]
            )

            if partida["gols_casa"] > partida["gols_fora"]:
                pontos += 3

            elif partida["gols_casa"] == partida["gols_fora"]:
                pontos += 1

        elif partida["selecao_fora_id"] == selecao["id"]:

            gols_pro += partida["gols_fora"]

            saldo += (
                partida["gols_fora"]
                - partida["gols_casa"]
            )

            if partida["gols_fora"] > partida["gols_casa"]:
                pontos += 3

            elif partida["gols_fora"] == partida["gols_casa"]:
                pontos += 1

    return {

        "nome": selecao["nome"],

        "grupo": selecao["grupo"],

        "pontos": pontos,

        "saldo": saldo,

        "gols_pro": gols_pro

    }


def tabela_classificacao(selecoes, partidas):

    grupo = input("Grupo: ").upper()

    tabela = []

    for selecao in selecoes:

        if selecao["grupo"].upper() == grupo:

            tabela.append(

                calcular_estatisticas(
                    selecao,
                    partidas
                )

            )

    tabela = sorted(

        tabela,

        key=lambda x:
        (
            x["pontos"],
            x["saldo"],
            x["gols_pro"]
        ),

        reverse=True

    )

    print()

    print("Pos Nome      Pts Saldo GP")

    pos = 1

    for time in tabela:

        print(

            pos,

            time["nome"],

            time["pontos"],

            time["saldo"],

            time["gols_pro"]

        )

        pos += 1


def total_gols_copa(partidas):

    total = 0

    for partida in partidas:

        total += partida["gols_casa"]

        total += partida["gols_fora"]

    return total


def media_gols_partida(partidas):

    if len(partidas) == 0:
        return 0

    return total_gols_copa(partidas) / len(partidas)


def filtrar_por_fase(partidas, selecoes):

    fase = input("Fase: ").lower()

    encontrou = False

    for partida in partidas:

        if partida["fase"].lower() == fase:

            casa = buscar_selecao_por_id(
                selecoes,
                partida["selecao_casa_id"]
            )

            fora = buscar_selecao_por_id(
                selecoes,
                partida["selecao_fora_id"]
            )

            print(

                casa["nome"],

                partida["gols_casa"],

                "x",

                partida["gols_fora"],

                fora["nome"]

            )

            encontrou = True

    if not encontrou:
        print("Nenhuma partida encontrada.")


