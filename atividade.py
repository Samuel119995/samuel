#for  i in range(1,10) :
     #print(i)

#while True:
    #valor = int(input(1,100))
    #if valor == 1
          #break
   # else:
        # print("...")

#for i in range(1,20,2) :
     #print(i)

#for i in range(1,30,2) :
     #print(i)

#n_str = input("Digite um número inteiro: ")
#n = int(n_str)
#soma_total = 0

#for i in range(1, n + 1):
  #soma_total += i
#print(f"A soma de 1 até {n} é: {soma_total}")

#for numero in range(1,50):
    #if numero % 3 == 0:
        #print(numero)

#while True:
   #valor = int(input("Digite o valor: "))
   #if valor == 0:
       #break
   #else:
       #print("...")

#numero = int(input("Digite um número para ver sua tabuada: "))
#print(f"\n--- Tabuada do {numero} ---")

#for i in range(1, 11):
  #resultado = numero * i
  #print(f"{numero} x {i} = {resultado}")

#print("----------------------")

for i in range(5):
        try:
            numero_str = input(f"Digite o {i+1}º número: ")
            numero = int(numero_str)
            if numero % 2 == 0:
                print(f"O número {numero} é PAR.")
            else:
                print(f"O número {numero} é ÍMPAR.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")
while True:
    try:
        numero = float(input("Digite um número (ou um número negativo para sair): "))
        if numero < 0:
        if numero >= 0:
            contador_positivos += 1

    except ValueError:
        print("Entrada inválida. Por favor, digite um número.")
print("Por favor, insira 10 números inteiros:")

for i in range(10):
    while True:
        try:
            numero = int(input(f"Digite o {i+1}º número: "))
        
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

    if numero % 2 == 0:
        soma_pares += numero
    else:
        soma_impares += numero

print(f"\nA soma dos números pares é: {soma_pares}")
print(f"A soma dos números ímpares é: {soma_impares}")

for i in range(5):
        while True:
            try:
                nota = float(input(f"Digite a {i+1}ª nota: "))
                notas.append(nota)
                break  
            except ValueError:
                
                print("Entrada inválida. Por favor, digite um número.")

media = sum(notas) / len(notas)

print(f"\nA média do aluno é: {media:.2f}")

if media >= 7:
        print("O aluno está APROVADO!")
else:
        print("O aluno está REPROVADO.")
calcular_situacao_aluno()

for i in range(3, int(math.sqrt(numero)) + 1, 2):
        if numero % i == 0:
            break 
num = int(input("Digite um número inteiro para verificar se é primo: "))
if verificar_primo(num):
    print(f"O número {num} é primo.")
else:
    print(f"O número {num} não é primo.")

    usuario     =   str(input('Qual seu usuário de Login? :'))
if  usuario ==  'walter':
    print('Usuário correto!')
    print(' ')
else:
    print('Usuário Incorreto!')
    print(' ')
senha   = str(input('Qual e sua senha de Login? :'))
if  senha   ==  'walter':
    print('Senha correta!')
    print(' ')
else:
    print('Senha Incorreta!')
    print(' ')

for numero in range(1, 11):
    quadrado = numero ** 2
    print(f"O quadrado de {numero} é {quadrado}")

    for letra in palavra:
    if letra in vogais:
      contador_vogais += 1
    return  contador_vogais
palavra_digitada = input("Digite uma palavra: ")
total_vogais = contar_vogais(palavra_digitada)
print(f"A palavra '{palavra_digitada}' possui {total_vogais} vogais.")

for i in range(10): 
    while True:
        try:
            numero = int(input(f"Digite o {i+1}º número: "))
            numeros_digitados.append(numero)
            break  
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

for num in numeros_digitados:  
    if 10 < num < 50: 
        contador += 1  
print(f"Foram digitados {len(numeros_digitados)} números.")
print(f"Dos números digitados, {contador} estão entre 10 e 50.")

for i in range(1, limite_multiplicador + 1):
  resultado = numero * i

  print(f"{numero} x {i} = {resultado}")