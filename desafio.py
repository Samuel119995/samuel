test_list = [(4,5), (4),(8,6,7),(1),(3,4,6,7)]

comprimento = int(input("Comprimento da tupla:"))

for i, v in enumerate(test_list):
    if len(v) == comprimento:
        test_list.remove(v)

        print(test_list)