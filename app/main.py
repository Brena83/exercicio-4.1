from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

store: dict[int, dict] = {}
next_id: int = 1


class TarefaIn(BaseModel):
    titulo: str
    concluida: Optional[bool] = False


class TarefaUpdate(BaseModel):
    titulo: Optional[str] = None
    concluida: Optional[bool] = None


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
def criar_tarefa(body: TarefaIn):
    global next_id
    tarefa = {"id": next_id, "titulo": body.titulo, "concluida": False}
    store[next_id] = tarefa
    next_id += 1
    return tarefa


@app.get("/tarefas/{id}")
def obter_tarefa(id: int):
    if id not in store:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return store[id]


@app.get("/tarefas")
def listar_tarefas():
    return list(store.values())


@app.put("/tarefas/{id}")
def atualizar_tarefa(id: int, body: TarefaUpdate):
    if id not in store:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    tarefa = store[id]
    if body.titulo is not None:
        tarefa["titulo"] = body.titulo
    if body.concluida is not None:
        tarefa["concluida"] = body.concluida
    return tarefa
