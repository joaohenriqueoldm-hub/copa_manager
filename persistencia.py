SEPARADOR = ";"


def montar_linha_selecao(s):
    return SEPARADOR.join([
        str(s["id"]),
        s["nome"],
        s["confederacao"],
        s["grupo"],
        str(s["ranking_fifa"]),
        str(s["titulos"])
    ])


def salvar_selecoes(caminho, selecoes):

    arquivo = open(caminho, "w", encoding="utf-8")

    for s in selecoes:
        arquivo.write(montar_linha_selecao(s) + "\n")

    arquivo.close()


def montar_selecao_da_linha(linha):

    partes = linha.split(SEPARADOR)

    return {
        "id": int(partes[0]),
        "nome": partes[1],
        "confederacao": partes[2],
        "grupo": partes[3],
        "ranking_fifa": int(partes[4]),
        "titulos": int(partes[5])
    }


def carregar_selecoes(caminho):

    selecoes = []

    try:

        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:

            linha = linha.strip()

            if linha == "":
                continue

            selecoes.append(montar_selecao_da_linha(linha))

        arquivo.close()

    except FileNotFoundError:
        pass

    return selecoes


# JOGADORES

def montar_linha_jogador(jogador):

    return SEPARADOR.join([
        str(jogador["id"]),
        jogador["nome"],
        str(jogador["selecao_id"]),
        jogador["posicao"],
        str(jogador["idade"]),
        str(jogador["gols"])
    ])


def salvar_jogadores(caminho, jogadores):

    arquivo = open(caminho, "w", encoding="utf-8")

    for jogador in jogadores:

        linha = montar_linha_jogador(jogador)

        arquivo.write(linha + "\n")

    arquivo.close()


def montar_jogador_da_linha(linha):

    partes = linha.split(SEPARADOR)

    jogador = {
        "id": int(partes[0]),
        "nome": partes[1],
        "selecao_id": int(partes[2]),
        "posicao": partes[3],
        "idade": int(partes[4]),
        "gols": int(partes[5])
    }

    return jogador


def carregar_jogadores(caminho):

    jogadores = []

    try:

        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:

            linha = linha.strip()

            if linha == "":
                continue

            jogador = montar_jogador_da_linha(linha)

            jogadores.append(jogador)

        arquivo.close()

    except FileNotFoundError:

        pass

    return jogadores



# PARTIDAS


def montar_linha_partida(partida):

    return SEPARADOR.join([
        str(partida["id"]),
        str(partida["selecao_casa_id"]),
        str(partida["selecao_fora_id"]),
        str(partida["gols_casa"]),
        str(partida["gols_fora"]),
        partida["fase"]
    ])


def salvar_partidas(caminho, partidas):

    arquivo = open(caminho, "w", encoding="utf-8")

    for partida in partidas:

        linha = montar_linha_partida(partida)

        arquivo.write(linha + "\n")

    arquivo.close()


def montar_partida_da_linha(linha):

    partes = linha.split(SEPARADOR)

    partida = {

        "id": int(partes[0]),

        "selecao_casa_id": int(partes[1]),

        "selecao_fora_id": int(partes[2]),

        "gols_casa": int(partes[3]),

        "gols_fora": int(partes[4]),

        "fase": partes[5]

    }

    return partida


def carregar_partidas(caminho):

    partidas = []

    try:

        arquivo = open(caminho, "r", encoding="utf-8")

        for linha in arquivo:

            linha = linha.strip()

            if linha == "":
                continue

            partida = montar_partida_da_linha(linha)

            partidas.append(partida)

        arquivo.close()

    except FileNotFoundError:

        pass

    return partidas