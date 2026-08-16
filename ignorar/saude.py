import yfinance as yf
import pandas as pd
import os
from temp.main import divisao_porcentagem, print_lista

balance = yf.Ticker("SBSP3.SA").balance_sheet
income_statement = yf.Ticker("SBSP3.SA").income_stmt
cash_flow = yf.Ticker("SBSP3.SA").cashflow
financials = yf.Ticker("SBSP3.SA").financials
info = yf.Ticker("SBSP3.SA").info

info_df = pd.DataFrame.from_dict(info, orient='index', columns=['Value'])

#EBITDA Contábil

operating_income = income_statement.loc['Operating Income']
operating_income_list = operating_income.to_list()

reconciled_depreciation = income_statement.loc['Reconciled Depreciation']
reconciled_depreciation_list = reconciled_depreciation.to_list()

#Liquidez Corrente 

current_assests = balance.loc['Current Assets']
current_assests_list = current_assests.to_list()

current_liabilities = balance.loc['Current Liabilities']
current_liabilities_list = current_liabilities.to_list()

current_ratio = divisao_porcentagem(current_assests_list, current_liabilities_list)

#Margem EBITDA

ebitida_margin = info_df.loc["ebitdaMargins"]
ebitida_margin_list = ebitida_margin.to_list()



#print_lista(current_ratio)
print(balance)
