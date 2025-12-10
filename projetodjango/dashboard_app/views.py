from django.shortcuts import render
import pandas as pd 
import os 
from django.conf import settings 
from django.http import HttpResponse

def importacao_excel(request):
    
    #df = pd.read_excel('\media\planilhas\planilha_modelo.xlsx')
    df = pd.read_excel(os.path.join(settings.BASE_DIR, 'media', 'planilhas', 'planilha_modelo.xlsx'))
    
    #dados alunos
    df_dados_alunos= df.iloc[7:, 1:3].reset_index(drop=True)
    df_dados_alunos = df_dados_alunos.dropna()
    df_dados_alunos.columns = ["MATRÍCULA", "NOME"]
    
    #situação
    #df_situacao = df_dados.iloc[:, -1]
    df_situacao = df.iloc[7:, -1].reset_index(drop=True)
    df_situacao.name = "SITUAÇÃO"
    
    #materias
    materias = []
    series_materias = df.iloc[5, 3:-1].reset_index(drop=True)
    series_materias = series_materias.dropna()
    for materia in series_materias:
        materias.append(materia)
    
    #separando dados
    df_dados_materias = df.iloc[7:, 3:-1].reset_index(drop=True)
    colunas_por_materia = 11
    
    blocos = []
    contagem = 0
    for i in range(0, df_dados_materias.shape[1], colunas_por_materia):
        bloco = df_dados_materias.iloc[:, i:i+colunas_por_materia].copy()
    
        bloco.columns = ["B1", "B2", "R1", "B3", "B4", "R2", "MÉDIA ANUAL", "MÉDIA R FINAL", "MÉDIA FINAL", "FALTAS", "FALTAS %"]
    
        bloco["MATÉRIA"] = materias[contagem]
        contagem+=1
        bloco = pd.concat([df_dados_alunos, bloco, df_situacao], axis=1)
        blocos.append(bloco)
        
        #parte final
        bloco_final = pd.concat(blocos, axis=0)

        return(HttpResponse(bloco_final.to_html()))
    

