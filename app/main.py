"""API REST de tarefas (TODO list) - Exercício 4.1."""

from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas", version="1.0.0")

# Armazenamento em memória: zera ao reiniciar a API.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class Tarefa(BaseModel):
    id: int
    titulo: str
    concluida: bool


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/tarefas", status_code=status.HTTP_201_CREATED, response_model=Tarefa)
def criar_tarefa(dados: TarefaIn) -> dict:
    global _proximo_id
    tarefa = {"id": _proximo_id, "titulo": dados.titulo, "concluida": False}
    _tarefas[_proximo_id] = tarefa
    _proximo_id += 1
    return tarefa
