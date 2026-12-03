# docksteps.md — Docker (AI Firewall gateway)

**Branch:** `feat/docker` (not `main`; `main` untouched; no `git` run).
**One command to start everything:** `docker compose up` (recommended `docker compose up --build --wait`).
**Scope:** FastAPI `gateway` + **uvicorn**, installing `gateway/requirements.txt` inside the image.
**No Ollama**, no database, no extra services, no secrets. Future services will be added later.

## Requirements (first run)

- **Docker Desktop installed + running.** If `docker info` says *paused* / *cannot connect*: open Docker Desktop or run `docker desktop restart`.
- **Internet on first run** (pull the `python:3.12-slim` image and `pip install -r requirements.txt`). Once the image is built, `docker compose up` just starts the container.
- **Code committed/pushed** to the branch. These are user-run commands; nothing here runs `git`.
- **Nothing pre-configured** on the professor's machine beyond Docker + internet.
- **PowerShell:** use **`curl.exe`**, not `curl` (`curl` = `Invoke-WebRequest`).

## Commands (PowerShell)

| Command | What it does |
|---|---|
| `git clone https://github.com/AISafeGateway/AIGateway.git` | Clone repo. *(User runs; not `git`-executed by me.)* |
| `Set-Location C:\ruta\AIGateway` | Go to repo folder (replace path). |
| `docker info` | Check **daemon** is alive; server version, resources; shows paused/cannot connect. |
| `docker version` | **Client** + **server** versions. |
| `docker desktop status` | Docker Desktop engine status. |
| `docker desktop restart` | Restart Docker Desktop / engine; can **unpause**. |
| `docker compose config` | Validate `docker-compose.yml`. |
| `docker compose build` | Build `gateway` image without starting. |
| `docker compose up` | **One command**: build `gateway`, install `requirements.txt`, start **Uvicorn + FastAPI**. |
| `docker compose up --build` | Same + **rebuild** `gateway`. |
| `docker compose up --build --wait` | Rebuild + **wait until `gateway` is `healthy`** (recommended first run). |
| `docker compose ps` | Status of `gateway`; ports; `healthy`. |
| `docker compose logs -f` | Follow logs (`... logs -f gateway`). |
| `docker compose restart` | Restart the service. |
| `docker compose down` | Stop + remove container + network. |
| `docker compose down -v` | Stop + remove **volumes** (none are used today). |

## Verify it works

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

> **Note:** `POST /v1/chat/completions` exists in `main.py` but proxies to Ollama. This Docker setup does **not** start Ollama, so that endpoint returns `502` until an LLM backend is added. `main.py` is intentionally left unchanged.

## Common gotchas

| Symptom | Cause / fix |
|---|---|
| `curl : No es posible conectar con el servidor remoto` | Nothing on `localhost:8000`; run `docker compose up` and keep it running; use another terminal; `docker compose ps`. |
| `cannot connect to the Docker daemon` / `npipe:////./pipe/dockerDesktopLinuxEngine` | Docker Desktop not running; open it; `docker info`; `docker desktop restart`. |
| `Docker Desktop is manually paused` | Unpause (Whale menu/Dashboard) or `docker desktop restart`. |
| `no configuration file provided: not found` | Not in repo; `Set-Location C:\ruta\AIGateway`. |
| `Bind for 0.0.0.0:8000 failed: port is already allocated` | Port 8000 in use; stop the other process or change the host port in `docker-compose.yml`. |
| Changes to `gateway/` don't appear | Rebuild: `docker compose up --build`. |
| `502` on `/v1/chat/completions` | No Ollama/LLM backend; out of scope for this Docker setup. |

## Stop

```powershell
docker compose down          # stop
docker compose down -v       # stop + remove volumes (none today)
```

## Status notes (honest)

- **Nothing in `main`.** Everything on **`feat/docker`**. **No `git` run** by this guide.
- **No PDF generated** (no PDF tool); this is **`.md`**; convert to PDF yourself if needed.
- `docker compose up --build --wait` starts FastAPI + uvicorn on port `8000`; `GET /health` **verified in a local test**; **professor/clean-machine + offline not verified**; **internet + Docker required on first run**.
