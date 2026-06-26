# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** Brena Dourado
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list** — gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e
PUT (atualizar).

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e/ou `concluida` |

## Decisões de implementação

- **FastAPI** foi escolhido pela sintaxe declarativa com Pydantic e suporte nativo a validação e documentação automática.
- O **store** é um dicionário em memória (`dict`) com chave inteira, e um contador `next_id` global garante IDs sequenciais únicos.
- O **404** é tratado via `HTTPException(status_code=404)` do FastAPI, retornado sempre que o `id` não existe no store.
- O **PUT** é parcial: apenas os campos enviados (não-`None`) são atualizados, permitindo atualizar `titulo` ou `concluida` separadamente.
