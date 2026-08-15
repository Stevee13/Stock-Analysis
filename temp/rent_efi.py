import yfinance as yf
import pandas as pd
import os
from temp.main import divisao_porcentagem

balance = yf.Ticker("SBSP3.SA").balance_sheet
income_statement = yf.Ticker("SBSP3.SA").income_stmt

common_stock_equity = balance.loc['Common Stock Equity']
common_stock_equity_list = common_stock_equity.to_list()

net_income = income_statement.loc['Net Income']
net_income_list = net_income.to_list()

total_reveneue = income_statement.loc['Total Revenue']
total_revenue_list = total_reveneue.to_list()

#ROE

final_ROE = divisao_porcentagem(net_income_list, common_stock_equity_list)

#MARGEM LIQUIDA

net_margin = divisao_porcentagem(net_income_list, total_revenue_list)

os.system("clear")
