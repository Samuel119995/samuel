db_alunos = list()
menu ='''
--ESCOLA SENAC--
[1] CASDATRAR
[2] RELATORIO
[3] SAIR
'''

while True:
    print(menu)
    opçao = int(input("Escolha uma opção: "))
    if opçao == 1:
       quantidade = int(input("quantidade de alunos serem castrado:"))
       for _ in range(quantidade):
        aluno = dict()
        aluno["nome"] = input("Nome: ")
        aluno["curso"] = input("Curso: ")
        notas = list()
        
        for i in range(3):
           notas.append(float(input(f"Digite a {i+1}º nota: ")))

        aluno["notas"] = notas
        aluno["media"] = sum(notas)/len(notas)

        db_alunos.append(aluno)

        print()
    elif opçao == 2:
       
       for aluno in db_alunos:
            if aluno["media"] >= 7:
                print(f"{aluno['nome']} está APROVADO com média {aluno['media']:.2f}")
            
            if aluno["media"] < 5:
                print(f"{aluno['nome']} está REPROVADO com média {aluno['media']:.2f}")
        
    elif opçao == 3:
        print("Até logo! Bye :)")
        break

    else:
        print("Opção Inválida")

