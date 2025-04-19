########################################
# LIONS/helpers/utils.py               #
# Dan Nelson:  dan.nelson1@gmail.com   #
########################################

import pandas as pd
from pathlib import Path

path_results = Path('/Users/dannelson/Desktop/LIONS-main/LIONS/data/'+ "results_new.xlsx")
path_accounts = Path('/Users/dannelson/Desktop/LIONS-main/LIONS/data/'+ "accounts.xlsx")
path_final = Path('/Users/dannelson/Desktop/LIONS-main/LIONS/data/'+ "final_results.xlsx")

df1 = pd.read_excel(path_results, header=0, sheet_name=0)
df2 = pd.read_excel(path_accounts)

df_merged = pd.merge(df2, df1, on="BUDGET_LINE", how="left")
df_merged.fillna(0, inplace=True)
print(df_merged.head())
df_merged.to_excel(path_final, index=False)
