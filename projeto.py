from m_pessoa import *
import os

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

menu = '''
[1] - CADASTRAR
[2] - LISTAR 
[3] - PESQUISAR
[4] - CALCULAR ESTATÍSTICAS
[5] - EXPORTAR DADOS
[6] - SAIR
'''

while True:
    limpar_tela()
    print(menu)

    try:
        op = int(input("Escolha uma opção: "))
    except ValueError:
        print("❌ Opção inválida! Digite apenas números.")
        input("\nPressione Enter para continuar...")
        continue

    match op:
        case 1:
            limpar_tela()
            nome = input("Nome: ")
            origem = input("Origem: ")
            destino = input("Destino: ")
            meio = input("Meio de Transporte: ")
            horario = input("Horário (HH:MM): ")
            saida = input("Saída (HH:MM): ")

            cadastrar_pessoa(nome, origem, destino, meio, horario, saida)
            print("✅ Usuário cadastrado com sucesso!")
            input("\nPressione Enter para continuar...")

        case 2:
            limpar_tela()
            print("📋 Lista de Pessoas:")
            print(listar_pessoas())
            input("\nPressione Enter para continuar...")

        case 3:
            limpar_tela()
            nome = input("Nome para pesquisa: ")
            resultado = buscar_por_nome(nome)
            print(resultado if resultado is not None else "❌ Nenhum resultado encontrado.")
            input("\nPressione Enter para continuar...")

        case 4:
            limpar_tela()
            estatisticas = calcular_estatisticas()
            if "mensagem" in estatisticas:
                print(estatisticas["mensagem"])
            else:
                print("📊 Estatísticas:")
                print(estatisticas)
            input("\nPressione Enter para continuar...")

        case 5:
            limpar_tela()
            print(exportar_dados_json())
            input("\nPressione Enter para continuar...")

        case 6:
            limpar_tela()
            print("👋 Finalizando o programa...")
            break

        case _:
            print("❌ Opção Inválida! Tente novamente.")
            input("\nPressione Enter para continuar...")
