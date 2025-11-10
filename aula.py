print("--CADASTRO DE USUARIO--")
NOME = input("Nome:")

while True:
    idade = int(input("Idade[>=0 e <150]: "))
    if idade >= 0 and idade < 150:
        break
    else:
        print("Error: Validation Excepted")

        while True:
            sexo = str(input("Sexo [m ou f]: ")).lower()
            if sexo == 'm' or sexo == 'f'
            break
        else:
            