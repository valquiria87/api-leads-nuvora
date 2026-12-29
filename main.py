"""API de Leads — Fase 1 do roadmap Engenheira de IA/ML (Valquiria / NUVORA IA).

Passo 1: rota /health.
Passo 2: POST /leads e GET /leads com banco de dados SQLite.
Próximos passos: score por regras, testes com pytest.
"""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field

BANCO = "leads.db"

app = FastAPI(
    title="API de Leads — NUVORA IA",
    description="Recebe leads, guarda e ordena por prioridade para prospecção SDR.",
    version="0.2.0",
)


def conectar():
    conexao = sqlite3.connect(BANCO)
    conexao.row_factory = sqlite3.Row
    return conexao


def criar_tabela():
    with closing(conectar()) as conexao:
        conexao.execute(
            """
            CREATE TABLE IF NOT EXISTS leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                empresa TEXT,
                email TEXT NOT NULL,
                telefone TEXT,
                origem TEXT,
                criado_em TEXT NOT NULL
            )
            """
        )
        conexao.commit()


criar_tabela()


class LeadEntrada(BaseModel):
    nome: str = Field(min_length=1)
    empresa: str | None = None
    email: EmailStr
    telefone: str | None = None
    origem: str | None = None

DOMINIOS_PESSOAIS = {"gmail.com", "hotmail.com", "yahoo.com", "outlook.com"}


def calcular_score(lead):
    score = 0
    dominio = lead["email"].split("@")[-1].lower()
    if dominio not in DOMINIOS_PESSOAIS:
        score += 20
    if lead.get("empresa"):
        score += 30
    if lead.get("telefone"):
        score += 20
    if (lead.get("origem") or "").lower() == "indicacao":
        score += 50
    return score


@app.get("/health")
def health():
    return {"status": "ok", "servico": "api-leads", "versao": "0.2.0"}


@app.post("/leads", status_code=201)
def criar_lead(lead: LeadEntrada):
    criado_em = datetime.now(timezone.utc).isoformat()
    with closing(conectar()) as conexao:
        cursor = conexao.execute(
            "INSERT INTO leads (nome, empresa, email, telefone, origem, criado_em) VALUES (?, ?, ?, ?, ?, ?)",
            (lead.nome, lead.empresa, lead.email, lead.telefone, lead.origem, criado_em),
        )
        conexao.commit()
        lead_id = cursor.lastrowid
    return {"id": lead_id, **lead.model_dump(), "criado_em": criado_em}


@app.get("/leads")
def listar_leads():
    with closing(conectar()) as conexao:
        linhas = conexao.execute("SELECT * FROM leads ORDER BY id").fetchall()
        leads = [dict(linha) for linha in linhas]
        for lead in leads:
            lead["score"] = calcular_score(lead)
        return sorted(leads, key=lambda lead: lead["score"], reverse=True)
