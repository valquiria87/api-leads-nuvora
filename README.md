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

## Modelo de ML (Fase 3)

Regressão logística (scikit-learn) prevendo a probabilidade de um lead
agendar, a partir de quatro sinais: e-mail corporativo, empresa informada,
telefone informado e origem indicação. Treino em 75% da base, prova nos
25% restantes — o modelo nunca é avaliado no que já viu.

- AUC na prova: 0,672 (0,5 é chute; acima de 0,7 é modelo forte)
- Pesos aprendidos: indicação 1,06 · e-mail corporativo 0,87 ·
  telefone 0,44 · empresa 0,37

Leitura: o modelo chegou sozinho ao mesmo ranking da análise da Fase 2
e mostrou que e-mail corporativo pesa mais que o dobro da empresa
informada — o score por regras pesava o contrário. Dado corrigindo regra.

Ressalva: base simulada e pequena (202 leads). O próximo passo honesto
é mais dados e mais sinais, não prometer precisão que não existe.

Ressalva: a base é simulada e os sinais foram embutidos na geração.
A análise confere a lógica; em dados reais, é ela que descobre os pesos.
