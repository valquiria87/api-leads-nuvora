# API de Leads — NUVORA IA

API em Python com FastAPI que recebe leads, guarda em banco de dados e devolve a lista ordenada por prioridade para prospecção SDR.

É a entrega da Fase 1 do meu roadmap para Engenheira de IA Aplicada: fundamentos de software com projeto real, não só certificado.

## Como rodar

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Depois abra http://127.0.0.1:8000/health — deve responder `{"status": "ok", ...}`.
Documentação interativa em http://127.0.0.1:8000/docs.

## Roteiro de construção

- [x] Passo 1 — rota `/health` funcionando
- [x] Passo 2 — `POST /leads` e `GET /leads` com banco de dados SQLite
- [ ] Passo 3 — score por regras (quem abordar primeiro)
- [ ] Passo 4 — testes com pytest
- [ ] Fase 2 — análise dos dados com Pandas
- [ ] Fase 3 — modelo de ML prevendo probabilidade de agendamento
