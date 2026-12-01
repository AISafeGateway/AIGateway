# docksteps.md — Docker + AI (AI Firewall)

**Branch:** `feat/docker-one-command-startup` (not `main`; `main` untouched; no `git` run).
**One command to start everything:** `docker compose up` (recommended `docker compose up --build --wait`).
**AI:** FastAPI `gateway` + **uvicorn** + **Ollama `llama3.2:3b`**; `POST /v1/chat/completions`; `GET /health`. **No DB, no secrets.**

## Requirements (first run)

- **Docker Desktop installed + running.** If `docker info` says *paused* / *cannot connect*: open Docker Desktop or `docker desktop restart`.
- **Internet on first run** (pull images `python`, `ollama/ollama`; `pip install -r requirements.txt`; `ollama pull llama3.2:3b`, ~2 GB + ~3.3 GB). If already pulled / volume `aigateway_ollama_models` exists, it **just starts services**.
- **Code committed/pushed** to the branch/`main`. These are user-run commands; nothing here runs `git`.
- **Nothing pre-configured** on the professor's machine beyond Docker + internet.
- **PowerShell:** use **`curl.exe`**, not `curl` (`curl` = `Invoke-WebRequest`); escape `"` as `\"` in `-d`, or use `-d @file.json`; `Invoke-WebRequest` can fail in **non-interactive** shells; **Git Bash / PowerShell 7** need no escaping. No **secrets**.
- **Not guaranteed offline** before images + model are downloaded once; not verified on a clean third-party machine.

## Commands (PowerShell)

| Command | What it does |
|---|---|
| `git clone https://github.com/AISafeGateway/AIGateway.git` | Clone repo. *(User runs; not `git`-executed by me.)* |
| `Set-Location C:\ruta\AIGateway` | Go to repo folder (replace path). |
| `docker info` | Check **daemon** is alive; server version, resources; shows paused/cannot connect. |
| `docker version` | **Client** + **server** versions. |
| `docker desktop status` | Docker Desktop engine status. |
| `docker desktop restart` | Restart Docker Desktop / engine; can **unpause** (no `unpause` cmd). |
| `docker compose config` | Validate `docker-compose.yml`. |
| `docker compose pull` | Pull/update images. |
| `docker compose build` | Build `gateway` image without starting. |
| `docker compose up` | **One command**: build `gateway`, pull `ollama/ollama`, start **Ollama + `llama3.2:3b` + Uvicorn + FastAPI**, install `requirements.txt`, `ollama pull llama3.2:3b`, persistent volume. |
| `docker compose up --build` | Same + **rebuild** `gateway`. |
| `docker compose up --build --wait` | Rebuild + **wait until `healthy`** + `ollama-model` completed (recommended first run). |
| `docker compose ps` | Status of `gateway`, `ollama`, `ollama-model`; ports; `healthy`. |
| `docker compose logs -f` | Follow logs (`... logs -f gateway`, `... ollama`, `... ollama-model`). |
| `docker compose restart` | Restart services. |
| `docker compose exec ollama ollama list` | List models (`llama3.2:3b`). |
| `docker compose down` | Stop + remove containers + network. **Model persists** in `aigateway_ollama_models`. |
| `docker compose down -v` | Stop + remove **volumes** (model would be re-pulled). |

## Talk to the AI (inside Docker)

### Health — FastAPI `gateway` (`localhost:8000`)

```powershell
curl.exe -sS http://localhost:8000/health
```

| Part | What it does |
|---|---|
| `curl.exe` | Real curl (**`curl` in PowerShell = `Invoke-WebRequest`**). |
| `-sS` | Silent + show errors. |
| `http://localhost:8000/health` | **FastAPI `GET /health`.** |
| Returns | `{"status":"ok"}`. |

### Ask the model — OpenAI-compatible `POST /v1/chat/completions`

```powershell
curl.exe -sS -X POST http://localhost:8000/v1/chat/completions -H "Content-Type: application/json" -d '{\"model\":\"llama3.2:3b\",\"messages\":[{\"role\":\"user\",\"content\":\"Hola\"}]}'
```

| Part | What it does |
|---|---|
| `curl.exe` | Real curl; **use `\"` for `"` in PowerShell**. |
| `-X POST` | HTTP POST. |
| `http://localhost:8000/v1/chat/completions` | **Your FastAPI app `gateway`, NOT Ollama directly.** |
| `-H "Content-Type: application/json"` | JSON content-type header. |
| `-d '{...}'` | Body. |
| `model` | `"llama3.2:3b"`. |
| `messages` | `[{"role":"user","content":"Hola"}]`; **must not be `[]`.** |
| Response | **OpenAI-compatible**: `{"choices":[{"message":{"content":...}}], "model":"llama3.2:3b", ...}` (**`llama3.2:3b` answers**; verified). |

**Alternative (no escaping):** save body to `cuerpo.json`, then
```powershell
curl.exe -sS -X POST http://localhost:8000/v1/chat/completions -H "Content-Type: application/json" -d @cuerpo.json
```
`-d @file` reads JSON from a file. **`curl.exe ... -d @-`** reads stdin. (Not `Invoke-WebRequest`.)

### Ollama directly (optional, no FastAPI) — `localhost:11434`

```powershell
curl.exe -sS http://localhost:11434/api/version
curl.exe -sS -X POST http://localhost:11434/v1/chat/completions -H "Content-Type: application/json" -d '{\"model\":\"llama3.2:3b\",\"messages\":[{\"role\":\"user\",\"content\":\"Hola\"}]}'
```

| Part | What it does |
|---|---|
| `http://localhost:11434/api/version` | Ollama version. |
| `http://localhost:11434/v1/chat/completions` | Ollama **OpenAI-compatible** (not via FastAPI). |
| In-app | Use `http://localhost:8000/...` (your API); Ollama is `http://ollama:11434` **inside** compose. |

## Common gotchas

| Symptom | Cause / fix |
|---|---|
| `curl : No es posible conectar con el servidor remoto` | Nothing on `localhost:8000`; run `docker compose up` and keep it running; use another terminal; `docker compose ps`. |
| `cannot connect to the Docker daemon` / `npipe:////./pipe/dockerDesktopLinuxEngine` | Docker Desktop not running; open it; `docker info`; `docker desktop restart`. |
| `Docker Desktop is manually paused` | Unpause (Whale menu/Dashboard) or `docker desktop restart`. |
| `no configuration file provided: not found` | Not in repo; `Set-Location C:\ruta\AIGateway`. |
| `condition service_completed_successfully of service ollama-model not met` | `ollama pull llama3.2:3b` not finished; wait; check `docker compose logs ollama-model`; use `docker compose up --wait`. |
| `messages [] is too short` / `invalid character 'm'...` | **PowerShell quoting**; escape `\"`, use `@file`, or Git Bash/PS7. |
| `Process finished with exit code 0` (`python main.py`) | `main.py` only defines `app`; **run `uvicorn app.main:app`** (or `docker compose up`). |
| `proxy not implemented yet` | Old skeleton; current app proxies to Ollama. |

## Stop

```powershell
docker compose down          # stop
docker compose down -v       # stop + remove volumes (re-pull model)
```

## Status notes (honest)

- **Nothing in `main`.** Everything on **`feat/docker-one-command-startup`**. **No `git` run.**
- **No PDF generated** (no PDF tool); this is **`.md`**; convert to PDF yourself if needed.
- `docker compose up --build --wait`, model `llama3.2:3b`, Ollama `11434`, FastAPI `8000`, proxy `/v1/chat/completions`, `/health` **verified in a local test**; **professor/clean-machine + offline not verified**; **internet + Docker + first-time pull required**.
