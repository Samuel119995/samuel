# def somar(value1,value2):
#     soma = value1 + value2
#     return soma

# print(somar(10,20))

# db_produtos = {
#     "prod01":{
#         "nome":"Arroz",
#         "preço": 5.90
#     },
#     "prod02":{
#         "nome":"macarrão",
#         "preço": 9.09
#     }
# }

# def calcula_Preços(dados):
#     total = 0
#     for i in dados.values():
#         total+=i["preço"]
#         return total
    
    
# print(f"soma valor total do produtos: R${calcula_Preços(db_produtos)}")


db_produtos = {
    "produto1":{
        "Nome":"Arroz",
        "Preços":6.99
    },

    "produto2":{
        "Nome":"Feijão",
        "Preços":7.09
    },

    "produto3":{
        "Nome":"Farofa",
        "Preços":10.99
    }
}

def media_Preços(dados):
    soma = 0
    for i in dados.values():
        soma+= i["Preços"]
        return soma/len(dados.values())
    
print(media_Preços(db_produtos))

def relatorio(dados):
    media = media_Preços(db_produtos)
    resultado = F'''
RELATÓRIO DE ÁNALISE DE Preços


EMPRESA:SENAC
RESPONSAVÉL:Davi saldanha
DATA:17/10/2025

MÉDIA DE Preços: {media_Preços(db_produtos)}
'''
    for i in dados.values():
        if i["Preços"]> media:
            resultado+= f"Produto: {i['Nome']} - Preços: {i['Preços']} - ACIMA DO Preços!\n"
        elif i["Preços"]< media:
            resultado+=  f"Produto: {i['Nome']} - Preços: {i['Preços']} - ABAIXO DO Preços!\n"
        else:
           resultado+=  f"Produto: {i['Nome']} - Preços: {i['Preços']} - Preços ESTAVEL!\n"
           return resultado
    return resultado

        
print(relatorio(db_produtos))


with open("relatorio.txt","w", encoding="utf-8") as arq:
    arq.write(relatorio(db_produtos))