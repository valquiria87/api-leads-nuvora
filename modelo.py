import sqlite3

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score

conexao = sqlite3.connect("leads.db")
df = pd.read_sql("SELECT * FROM leads", conexao)
conexao.close()

df["email_corporativo"] = ~df["email"].str.split("@").str[-1].isin(
    ["gmail.com", "hotmail.com", "yahoo.com", "outlook.com"]
)
df["tem_empresa"] = df["empresa"].notna()
df["tem_telefone"] = df["telefone"].notna()
df["indicacao"] = df["origem"].str.lower() == "indicacao"

X = df[["email_corporativo", "tem_empresa", "tem_telefone", "indicacao"]].astype(int)
y = df["agendou"]

X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.25, random_state=42
)

modelo = LogisticRegression(max_iter=1000)
modelo.fit(X_treino, y_treino)

probabilidades = modelo.predict_proba(X_teste)[:, 1]
print("AUC do modelo:", round(roc_auc_score(y_teste, probabilidades), 3))
print("Pesos aprendidos:")
for nome, peso in zip(X.columns, modelo.coef_[0]):
    print(f"{nome}: {peso:.2f}")