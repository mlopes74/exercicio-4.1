"""API REST de tarefas (TODO list) - Exercício 4.1."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas", version="1.0.0")

# Armazenamento em memória: zera ao reiniciar a API.
_tarefas: dict[int, dict] = {}
_proximo_id = 1


class TarefaIn(BaseModel):
    titulo: str


class TarefaUpdate(BaseModel):
    titulo: str
    concluida: bool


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


def _buscar(tarefa_id: int) -> dict:
    tarefa = _tarefas.get(tarefa_id)
    if tarefa is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    return tarefa


@app.get("/tarefas", response_model=list[Tarefa])
def listar_tarefas() -> list[dict]:
    return list(_tarefas.values())


@app.get("/tarefas/{tarefa_id}", response_model=Tarefa)
def obter_tarefa(tarefa_id: int) -> dict:
    return _buscar(tarefa_id)


@app.put("/tarefas/{tarefa_id}", response_model=Tarefa)
def atualizar_tarefa(tarefa_id: int, dados: TarefaUpdate) -> dict:
    tarefa = _buscar(tarefa_id)
    tarefa["titulo"] = dados.titulo
    tarefa["concluida"] = dados.concluida
    return tarefa
