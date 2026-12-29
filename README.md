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
- [x] Passo 3 — score por regras (quem abordar primeiro)
- [x] Passo 4 — testes com pytest
- [x] Fase 2 — análise dos dados com Pandas
- [x] Fase 3 — modelo de ML prevendo probabilidade de agendamento

## Análise dos dados (Fase 2)

Base simulada de 202 leads gerada por `gerar_dados.py`, analisada com Pandas em `analise.py`.
Taxa geral de agendamento: 31,7%.

| Sinal | Taxa de agendamento |
|---|---|
| Origem: indicação | 51,4% |
| E-mail corporativo | 43,9% |
| Origem: site | 40,0% |
| Tem empresa | 34,5% |
| Tem telefone | 34,0% |
| Origem: instagram | 28,6% |
| Origem: evento | 27,3% |
| Origem: google | 13,5% |

Leitura: indicação é o sinal mais forte, seguida de e-mail corporativo.
O score por regras já pesava nessa ordem; a análise sugere dar mais peso
ao e-mail corporativo do que à empresa informada.

Ressalva: a base é simulada e os sinais foram embutidos na geração.
A análise confere a lógica; em dados reais, é ela que descobre os pesos.
