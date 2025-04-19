########################################
# LIONS/helpers/get_results.py         #
# Dan Nelson:  dan.nelson1@gmail.com   #
########################################

import pandas as pd
from pathlib import Path

def group_them() -> None:
    path_ledger = Path('/Users/dannelson/Desktop/LIONS-main/LIONS/data/'+ "Ledger 24-25.xlsx")

    df_ledger = pd.read_excel(path_ledger, usecols=[4,5,6])

    results = df_ledger.groupby('BUDGET_LINE').sum('AMOUNT')

    print(results.info())
    results.to_excel('data/results_new.xlsx', columns=['AMOUNT'], index=True)
