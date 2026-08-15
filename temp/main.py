import yfinance as yf
import pandas as pd
import os

balance = yf.Ticker("SBSP3.SA").balance_sheet
income_statement = yf.Ticker("SBSP3.SA").income_stmt



def divisao_porcentagem(list, list2):
    temp_list = []

    for i in range(len(list)):
        resultado = (list[i]/list2[i])
        temp_list.append(resultado)
    return temp_list

def print_lista(list):
    os.system("clear")

    for i in range(len(list)):
        print(f"{list[i]:.2f}%")


os.system("clear")


