import pandas as pd
import matplotlib.pyplot as plt
from parse import parse
import pdfplumber, os

pdf = pdfplumber.open("/home/pdro_estevam/Documentos/RI_Sabesp.pdf")

page_test = pdf.pages[1]
text_exemple = page_test.extract_text_simple().upper()

list_tables = text_exemple.split("\n")

dicionario = {"RECEITA DE SERVIÇOS DE SANEAMENTO": [],
              "REDUTORA DE ÁGUA/ESGOTO": [],
              "ATIVO FINANCEIRO (INDENIZAÇÃO)": [],
              "TRIBUTOS (PIS/COFINS/TRCF)": [],
              "RECEITA DE ENERGIA": [],
              "RECEITA LÍQUIDA DE SERVIÇOS DE": [],
              "RECEITA DE CONSTRUÇÃO": [],
              "RECEITA LÍQUIDA": [],
              "CUSTOS DE CONSTRUÇÃO": [],
              "CUSTOS E DESPESAS": [],
              "OUTRAS RECEITAS/(DESPESAS) OPERACIONAIS": [],
              "RESULTADO DA EQUIVALÊNCIA PATRIMONIAL": [],
              "EBITDA": [],
              "MARGEM EBITDA": [],
              "DEPRECIAÇÃO E AMORTIZAÇÃO": [],
              "EBIT": [],
              "IMPOSTO DE RENDA E CONTRIBUIÇÃO SOCIAL": [],
              "LUCRO LÍQUIDO": [],
              "MARGEM LÍQUIDA": [],
              "LUCRO POR AÇÃO (R$)": []}

os.system("clear")

for i in range(len(list_tables)):
    for k in dicionario.keys():
        if k in list_tables[i]:
            dicionario[k].append(list_tables[i])


teste2 = dicionario["RECEITA DE SERVIÇOS DE SANEAMENTO"]

separado = teste2[0].split()

print(separado)

separado = [i for i in separado if "." in i  or "," in i or i.isnumeric()] #Deu certo


print(separado)




 


