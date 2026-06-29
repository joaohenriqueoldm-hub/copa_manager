# ACABOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOUUUUUUUUUUUUUUUUUUUUU!!!!!!!
# FINALMENTEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE
from utils import ler_inteiro
from persistencia import *
from selecoes import *
from jogadores import *
from partidas import *

CAMINHO_SELECOES = "selecoes.txt"
CAMINHO_JOGADORES = "jogadores.txt"
CAMINHO_PARTIDAS = "partidas.txt"

selecoes = carregar_selecoes(CAMINHO_SELECOES)
jogadores = carregar_jogadores(CAMINHO_JOGADORES)
partidas = carregar_partidas(CAMINHO_PARTIDAS)

while True:

    print(f"""
                 COPA MANAGER 2026 
    Temos {len(selecoes)} seleções cadastradas.\n
    ====== SELEÇÕES ======
    1  - Cadastrar seleção
    2  - Listar seleções
    3  - Buscar seleção
    4  - Ordenar seleções
    5  - Filtrar seleções

    ====== JOGADORES ======
    6  - Cadastrar Jogador
    7  - Listar Jogadores
    8  - Filtrar Jogadores
    9  - Ordenar Jogadores
    10 - Estatísticas
    11 - Maior Artilheiro

    ====== PARTIDAS ======
    12 - Cadastrar Partida
    13 - Listar Partidas
    14 - Classificação do grupo
    15 - Estatísticas da Copa
    16 - Filtrar partidas por fase

    17 - Salvar
    
    0  - Sair""")
    opcao = input("\nEscolha: ")


    # SELEÇÕES


    if opcao == "1":
        cadastrar_selecao(selecoes)

    elif opcao == "2":
        listar_selecoes(selecoes)

    elif opcao == "3":
        buscar_por_nome(selecoes)

    elif opcao == "4":
        ordenar_selecoes(selecoes)

    elif opcao == "5":
        filtrar_selecoes(selecoes)

    
    # JOGADORES
    

    elif opcao == "6":
        cadastrar_jogador(jogadores, selecoes)

    elif opcao == "7":
        listar_jogadores(jogadores, selecoes)

    elif opcao == "8":

        print("\n1 - Posição")
        print("2 - Faixa de idade")
        print("3 - Nome da seleção")

        escolha = input("Escolha: ")

        if escolha == "1":
            filtrar_por_posicao(jogadores, selecoes)

        elif escolha == "2":
            filtrar_por_idade(jogadores, selecoes)

        elif escolha == "3":
            filtrar_por_selecao(jogadores, selecoes)

    elif opcao == "9":
        ordenar_jogadores(jogadores, selecoes)

    elif opcao == "10":

        print("\nSeleções:")

        for s in selecoes:
            print(s["id"], "-", s["nome"])

        id_sel = ler_inteiro("Escolha o ID: ")

        total = total_gols_da_selecao(jogadores, id_sel)
        media = media_idade_da_selecao(jogadores, id_sel)

        print("\nTotal de gols:", total)
        print("Média de idade:", round(media, 2))

    elif opcao == "11":
        mostrar_artilheiro(jogadores, selecoes)

    
    # PARTIDAS
    

    elif opcao == "12":
        cadastrar_partida(partidas, selecoes)

    elif opcao == "13":
        listar_partidas(partidas, selecoes)

    elif opcao == "14":
        tabela_classificacao(selecoes, partidas)

    elif opcao == "15":

        print("\n=== ESTATÍSTICAS DA COPA ===")

        print("Total de gols:",
              total_gols_copa(partidas))

        print("Média de gols por partida:",
              round(media_gols_partida(partidas), 2))

    elif opcao == "16":
        filtrar_por_fase(partidas, selecoes)

    
    # SISTEMA
    

    elif opcao == "17":

        salvar_selecoes(
            CAMINHO_SELECOES,
            selecoes
        )

        salvar_jogadores(
            CAMINHO_JOGADORES,
            jogadores
        )

        salvar_partidas(
            CAMINHO_PARTIDAS,
            partidas
        )

        print("Dados salvos!")

    elif opcao == "0":

        salvar_selecoes(
            CAMINHO_SELECOES,
            selecoes
        )

        salvar_jogadores(
            CAMINHO_JOGADORES,
            jogadores
        )

        salvar_partidas(
            CAMINHO_PARTIDAS,
            partidas
        )

        print("Todos os dados foram salvos.")
        print("Até a próxima!")

        break

    else:
        print("Opção inválida.")

    input("\nPressione ENTER para continuar...")