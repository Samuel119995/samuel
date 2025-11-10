import random

lista =["A","B","C"]

for i, v in enumerate(lista):
    print(f"{i}: {v}")

    nomes = ["Maria", "Ana", "Amanda", "Louise", "Rafael", "Hiago", "Jonnhatan", "Jose", "Felipe"]

result_list = []

consulta_nome = input("Pesquisa Nomes:")

for i, v in enumerate(nomes):
    if v.startswith(consulta_nome):
        result_list.append(i)

        print(f"Foi identificado {len(result_list)} ocorrência da pesquisa!\nPosições: {result_list}")



list_numbers = []
list_positions = []

for i in range(50):
    list_numbers.append(random.randint(0,100))

    value = int(input("Valor Procurado:"))


for i, v in enumerate(list_numbers):
    if value == v:
        list_positions.append(i)

print(f"Foi identificado {len(list_positions)} ocorrência da pesquisa!\nPosições: {list_positions}")

tupla_a = (7.0, 6.5, 8.4)
tupla_b = ("Roberto", 8.9, "Louisi", 8.5)
tupla_c = (
    ("Ovos",10.99)
    ("Arroz", 4.99)
    ("Feijão", 8.99)
)

print(tupla_a[0])
print(tupla_b[-1])
print(tupla_c[0])
print(tupla_c[0][0])






