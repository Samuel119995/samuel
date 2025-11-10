setores = []
consumos = []
meta = float(input("Defina a meta de consumo (kWh): "))

while True:
        print("\n--- MENU DE OPÇÕES ---")
        print("1 - Cadastrar consumo de um setor")
        print("2 - Exibir relatório geral")
        print("3 - Exibir setores que ultrapassaram a meta")
        print("4 - Calcular consumo total e média de consumo")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do setor: ")
            consumo = float(input("Consumo (kWh): "))
            setores.append(nome)
            consumos.append(consumo)
            print(f"Setor '{nome}' cadastrado com {consumo} kWh.")

        elif opcao == "2":
            if setores:
                print("\n--- RELATÓRIO GERAL ---")
                for i in range(len(setores)):
                    print(f"Setor: {setores[i]} - Consumo: {consumos[i]} kWh")
            else:
                print("Nenhum setor cadastrado.")

        elif opcao == "3":
            print("\n--- SETORES QUE ULTRAPASSARAM A META ---")
            encontrados = False
            for i in range(len(setores)):
                if consumos[i] > meta:
                    print(f"{setores[i]} - {consumos[i]} kWh (Meta: {meta} kWh)")
                    encontrados = True
            if not encontrados:
                print("Nenhum setor ultrapassou a meta.")

        elif opcao == "4":
            if consumos:
                total = sum(consumos)
                media = total / len(consumos)
                print(f"\nConsumo total: {total:.2f} kWh")
                print(f"Média de consumo: {media:.2f} kWh")
            else:
                print("Nenhum setor cadastrado.")

        elif opcao == "5":
            print("Encerrando o programa. Até mais!")
            break

        else:
            print("Opção inválida. Tente novamente.")

