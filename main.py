"""API de Leads — Fase 1 do roadmap Engenheira de IA/ML (Valquiria / NUVORA IA).

Passo 1: rota /health funcionando.
Próximos passos: POST /leads, GET /leads, score por regras, testes com pytest.
"""
from fastapi import FastAPI

app = FastAPI(
    title="API de Leads — NUVORA IA",
    description="Recebe leads, guarda e ordena por prioridade para prospecção SDR.",
    version="0.1.0",
)


@app.get("/health")
def health():
    return {"status": "ok", "servico": "api-leads", "versao": "0.1.0"}
