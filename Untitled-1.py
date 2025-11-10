numbers = [] 
numbers = list ()

numbers = [10,15,16,3,4,9,7,8]
print (f"{numbers}")

print(f"{numbers[5]}")

numbers [2] = 100
print (f"{numbers}")


#print(f"{numbers[20]}")


#numbers.append(10000)
#print(f"{numbers}")



#numbers.pop()
#print(f"{numbers}")


#numbers.pop(0)
#print(f"{numbers}")


#numbers.insert(1, -100)
#print(f"-->{numbers}")


#print(f"TAMANHO DA LISTA: {len(numbers)}")


lista_numero = list()

for i in range(5):
    lista_numero.append(int(input("Digite um valor")))
print(f"Soma do 1º e último elemento: {lista_numero [0] + lista_numero[-1]}")

lista_numero[1] = -1
print(f"{lista_numero}")

print(f"produto da 2º e penúltimo posição: {lista_numero[1] * lista_numero[-2]}")

listas_notas = list()
for i in range(4):
    listas_notas.append(float(input("Digite sua nota:")))


for i in range(0, len(listas_notas)):
    print(f"(1+1)º Nota: {listas_notas[i]}")


    print(f"{(listas_notas)/len(listas_notas)}")


lista_media = list()

for i in range(10):
    print(f"Inseção de noats: Aluno{i+1}")
    for i in range(4):
        nota = float(input(f"Digite a {i+1}º NOta>"))
        soma += nota
        soma =0
        lista_media.append(soma/4)

        print(listas_notas)



