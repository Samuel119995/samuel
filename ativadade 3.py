alunos = {
    "Aluno1": {
        "Nome": "Ana Julia",
        "Notas": (8.3, 4.3, 8.5)
    },
    "Aluno2": {
        "Nome": "Lucas",
        "Notas": (4.5, 5.0, 3.5)
    },
    "Aluno3": {
        "Nome": "João",
        "Notas": (7.5, 8.5, 10)
    }
}


def media_notas(dados):
    soma = 0
    for aluno in dados.values():
        notas = aluno["Notas"]
        media_aluno = sum(notas) / len(notas)
        soma += media_aluno
    media_geral = soma / len(dados)
    return media_geral

def relatorio(dados):
    media_geral = media_notas(dados)
    resultado = f'''
RELATÓRIO DE ANÁLISE DE NOTAS

EMPRESA: SENAC
RESPONSÁVEL: Davi Saldanha
DATA: 17/10/2025

MÉDIA GERAL DAS NOTAS: {media_geral:.2f}
'''

    for aluno in dados.values():
        media_aluno = sum(aluno["Notas"]) / len(aluno["Notas"])
        if media_aluno > media_geral:
            status = "APROVADO"
        elif media_aluno < media_geral:
            status = "REPROVADO"
        else:
            status = "RECUPERAÇÃO"

        resultado += f"Aluno: {aluno['Nome']} - Média: {media_aluno:.2f} - {status}\n"
    return resultado

print(relatorio(alunos))

        
print(relatorio(alunos))



def mostrar_boas_vindas(nome):
    print(f"Bem-vindo(a), {nome}! Que bom ter você aqui.")




def calcular_desconto(preco, percentual):
    return preco - (preco * percentual / 100)

print(calcular_desconto(100, 10)) 
print(calcular_desconto(200, 20)) 
print(calcular_desconto(300, 30)) 

def situacao_aluno(media):
    if media >= 7:
        return 'Aprovado'
    elif media >= 5:
        return 'Recuperação'
    else:
        return 'Reprovado'
    
    

def converter_tempo(minutos, formato='horas'):
    if formato == 'horas':
        return minutos / 60
    elif formato == 'segundos':
        return minutos * 60
    
def somar_lista(lista_numeros):
    return sum/len(lista_numeros)

print(somar_lista([1, 2, 3, 4, 5]))  


def dobro(x):
    return x * 2

print(dobro(dobro(3)))  


