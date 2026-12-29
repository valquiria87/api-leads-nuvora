from fastapi.testclient import TestClient

from main import app, calcular_score

cliente = TestClient(app)


def test_health():
    resposta = cliente.get("/health")
    assert resposta.status_code == 200
    assert resposta.json()["status"] == "ok"


def test_score_lead_forte():
    lead = {
        "email": "maria@empresa.com",
        "empresa": "Empresa Exemplo",
        "telefone": "64999999999",
        "origem": "indicacao",
    }
    assert calcular_score(lead) == 120


def test_score_lead_fraco():
    lead = {"email": "joao@gmail.com", "origem": "instagram"}
    assert calcular_score(lead) == 0