import pandas as pd
import json
from datetime import datetime


pessoas = []

def cadastrar_pessoa(nome, origem, destino, meio_transporte, horario, saida):
    pessoa = {
        "Nome": nome,
        "Origem": origem,
        "Destino": destino,
        "MeioTransporte": meio_transporte,
        "Horario": horario,
        "Saida": saida
    }
    pessoas.append(pessoa)

def listar_pessoas():
    if not pessoas:
        return "Nenhum cadastro encontrado."
    return pd.DataFrame(pessoas)

def buscar_por_nome(nome):
    resultado = [p for p in pessoas if p["Nome"].lower() == nome.lower()]
    return pd.DataFrame(resultado) if resultado else None

def calcular_estatisticas():
    if not pessoas:
        return {"mensagem": "Nenhum dado disponível para estatísticas."}

    df = pd.DataFrame(pessoas)

    def parse_hora(h):
        try:
            return datetime.strptime(h, "%H:%M")
        except:
            return None

    df["Horario_dt"] = df["Horario"].apply(parse_hora)
    df["Saida_dt"] = df["Saida"].apply(parse_hora)

    if df["Horario_dt"].isnull().all() or df["Saida_dt"].isnull().all():
        return {"mensagem": "Não foi possível calcular tempo médio: horários inválidos."}

    
    df["TempoDeslocamento"] = (df["Saida_dt"] - df["Horario_dt"]).dt.total_seconds() / 60

    tempos_validos = df["TempoDeslocamento"].dropna()
    tempo_medio = tempos_validos.mean() if not tempos_validos.empty else 0

    
    meios_mais_usados = df["MeioTransporte"].value_counts().to_dict()

    
    df["Hora"] = df["Horario_dt"].dt.hour
    horarios_populares = df["Hora"].value_counts().to_dict()

    estatisticas = {
        "TempoMedioDeslocamento (min)": round(tempo_medio, 2),
        "MeiosMaisUsados": meios_mais_usados,
        "HorariosPopulares": horarios_populares
    }

    return estatisticas

def exportar_dados_json():
    if not pessoas:
        return "Nenhum dado para exportar."

    df = pd.DataFrame(pessoas)
    estatisticas = calcular_estatisticas()

    df.to_json("dados_brutos.json", orient="records", indent=4, force_ascii=False)
    with open("estatisticas.json", "w", encoding="utf-8") as f:
        json.dump(estatisticas, f, indent=4, ensure_ascii=False)

    return "📁 Dados exportados com sucesso: 'dados_brutos.json' e 'estatisticas.json'."
