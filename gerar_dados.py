import random
import sqlite3

random.seed(42)

ORIGENS = ["indicacao", "instagram", "site", "google", "evento"]
DOMINIOS = ["empresa.com", "negocio.com.br", "gmail.com", "hotmail.com", "outlook.com"]

conexao = sqlite3.connect("leads.db")
conexao.execute("ALTER TABLE leads ADD COLUMN agendou INTEGER DEFAULT 0")

for i in range(1, 201):
    origem = random.choice(ORIGENS)
    dominio = random.choice(DOMINIOS)
    empresa = f"Empresa {i}" if random.random() < 0.7 else None
    telefone = f"6499{random.randint(100000, 999999)}" if random.random() < 0.8 else None

    chance = 0.05
    if origem == "indicacao":
        chance += 0.35
    if dominio not in {"gmail.com", "hotmail.com", "outlook.com"}:
        chance += 0.15
    if empresa:
        chance += 0.10
    if telefone:
        chance += 0.10

    agendou = 1 if random.random() < chance else 0
    conexao.execute(
        "INSERT INTO leads (nome, empresa, email, telefone, origem, criado_em,agendou) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (f"Lead {i}", empresa, f"lead{i}@{dominio}", telefone, origem, "2026-12-29", agendou),
    )

conexao.commit()
conexao.close()
print("200 leads gerados")