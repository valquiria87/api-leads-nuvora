import sqlite3

import pandas as pd

conexao = sqlite3.connect("leads.db")
df = pd.read_sql_query("SELECT * FROM leads", conexao)
conexao.close()

print("total de leads:", len(df))
print("total geral de agendamento:", round(df["agendou"].mean() * 100, 1), "%")
print()
print("por origem:")
print(df.groupby("origem")["agendou"].agg(["count", "mean"]).round(3))

df["email_corporativo"] = ~df["email"].str.split("@").str[-1].isin(
    ["gmail.com", "hotmail.com", "yahoo.com", "outlook.com"]
)
df["tem_empresa"] = df["empresa"].notna()
df["tem_telefone"] = df["telefone"].notna()

for coluna in ["email_corporativo", "tem_empresa", "tem_telefone"]:
    print()
    print(coluna)
    print(df.groupby(coluna)["agendou"].agg(["count", "mean"]).round(3))