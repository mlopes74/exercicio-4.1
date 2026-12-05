# Exercício 4.1 — API REST de tarefas (TODO list)

**Aluno:** Marcos Lopes Meira
**Disciplina:** Governo Digital (Mestrado IDP), Módulo 3, Aula 6: APIs REST

API REST em FastAPI com armazenamento em memória (um `dict`, que zera ao reiniciar). Roda em `http://localhost:8000`.

## Contrato da API

Recurso `tarefa`: `{"id": 1, "titulo": "estudar APIs", "concluida": false}`

| Método | Rota | Corpo de entrada | Resposta (status + corpo) |
|---|---|---|---|
| GET | `/health` | — | `200` `{"status":"ok"}` |
| POST | `/tarefas` | `{"titulo": "<str>"}` | `201` `{"id":<int>,"titulo":"<str>","concluida":false}` |
| GET | `/tarefas` | — | `200` `[ ...tarefas... ]` |
| GET | `/tarefas/{id}` | — | `200` a tarefa; `404` se não existe |
| PUT | `/tarefas/{id}` | `{"titulo": "<str>", "concluida": <bool>}` | `200` a tarefa atualizada; `404` se não existe |

Regras:

1. `id` autoincrementa a partir de `1`.
2. `concluida` é booleano e começa `false` no POST.
3. O PUT substitui `titulo` e `concluida` e devolve a tarefa atualizada.

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

A documentação interativa fica em `http://localhost:8000/docs`.

## Exemplos com curl

```bash
curl -s localhost:8000/health
# {"status":"ok"}

curl -s -X POST localhost:8000/tarefas -H "Content-Type: application/json" -d '{"titulo":"estudar APIs"}'
# 201 {"id":1,"titulo":"estudar APIs","concluida":false}

curl -s localhost:8000/tarefas/1
# {"id":1,"titulo":"estudar APIs","concluida":false}

curl -s localhost:8000/tarefas
# [{"id":1,"titulo":"estudar APIs","concluida":false}]

curl -s -X PUT localhost:8000/tarefas/1 -H "Content-Type: application/json" -d '{"titulo":"estudar APIs REST","concluida":true}'
# {"id":1,"titulo":"estudar APIs REST","concluida":true}

curl -s -o /dev/null -w "%{http_code}\n" localhost:8000/tarefas/99
# 404
```
