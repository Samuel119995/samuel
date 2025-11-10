
#produto = ["Arroz", "Feijao", "Carne Moida", "Cuscuz", "Bife"]
#preços = [8.03, 10.65, 12.99, 5.06, 55.60]

#nomeproduto = input("Digite o seu produto:")

#posição = produto.index(nomeproduto)

#print(f"O preço de {nomeproduto} é R$ {preços[posição]:.2f}")

#media = sum(preços) / len(preços)
#print(f"A média dos preços é R${media:.2f}")


alunos=[("Jefferson",17,8),("Maria",16,7.5),("Clayton",18,10),("Junim",16,6.5),("Zequinha",15,4.5),("Janaina",16,6.7)]

for aluno in alunos:
    if aluno[2]>=7:
        print(f'''
informaçõesdo aluno:
              
    Nome:{alunos[0]}
    Idade:{alunos[1]}anos
    Media:{alunos[2]:.1F}
    
''')

soma=0
for aluno in alunos:
    soma+=aluno[2]

    mediaDaTurma = soma/len(alunos)

    print("media do aluno é round")

