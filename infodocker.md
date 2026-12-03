# AI Firewall — Docker usage

This document explains how the Docker setup works and what each command does.
It is written for the `feat/docker` branch.

## What this setup runs

- **One service: `gateway`** — the FastAPI app served by **uvicorn**.
- It is built from `gateway/Dockerfile`, which installs `gateway/requirements.txt`
  and starts `uvicorn app.main:app` on port `8000`.
- **No Ollama**, no database, no volumes, no secrets, no extra services.
- `gateway/app/main.py` is **not modified** by this setup.

## Prerequisites

- **Docker Desktop** installed and running.
- **Internet on the first run** (pull `python:3.12-slim`, install `requirements.txt`).
- Run the commands from the repository root:

```cmd
cd /d C:\Repotfg\AIGateway
```

## Command reference

| Command | What it does | When to use |
|---|---|---|
| `docker info` | Shows the Docker daemon status, server version and resources. | Check that Docker is alive. If it says *cannot connect* or *paused*, Docker Desktop is not running. |
| `docker version` | Shows the Docker client and server versions. | Diagnose client/engine version mismatch. |
| `docker desktop status` | Shows Docker Desktop engine status. | Quick check of Docker Desktop. |
| `docker desktop restart` | Restarts Docker Desktop / the engine. | Docker stuck, paused or not responding. |
| `docker compose config` | Validates `docker-compose.yml` and prints the resolved configuration. | Check the file before starting anything. |
| `docker compose config --services` | Lists the services defined in the compose file. | Confirm that only `gateway` is defined (no `ollama`). |
| `docker compose build` | Builds the `gateway` image: pull base image, install `requirements.txt`, copy the app. | Build without starting. |
| `docker compose build --no-cache` | Same as above but ignores the build cache. | Force a clean rebuild after dependency issues. |
| `docker compose up` | Builds (if needed) and starts the service in the foreground. Logs are shown in the terminal. | First run or debugging. `Ctrl+C` stops it. |
| `docker compose up -d` | Starts the service in the background (detached). | Normal daily start. |
| `docker compose up --build` | Rebuilds the image and starts the service in the foreground. | After changing the Dockerfile or `requirements.txt`. |
| `docker compose up -d --build --wait` | Rebuilds, starts in the background and waits until the container is **healthy**. Returns only when ready. | Recommended first run and after code/dependency changes. |
| `docker compose ps` | Shows the running container, its status, health and published ports. | Check that `gateway` is up and `healthy`. |
| `docker compose ps -a` | Same as above, including stopped containers. | See containers that exited or crashed. |
| `docker compose logs -f gateway` | Follows the `gateway` logs in real time. | Watch uvicorn requests and errors. `Ctrl+C` only exits the logs. |
| `docker compose logs --tail=100 gateway` | Shows the last 100 log lines. | Quick look without following. |
| `docker compose restart` | Restarts the service without rebuilding. | Apply a restart without code changes. |
| `docker compose exec gateway sh` | Opens a shell inside the running container. | Inspect files or the environment. Type `exit` to leave. |
| `docker compose down` | Stops and removes the container and the network. The image stays. | Stop everything when you are done. |
| `docker compose down -v` | Same as above and also removes named volumes (none are used today). | Full cleanup. |
| `docker image ls` | Lists local Docker images. | Confirm the `aigateway-gateway` image exists. |

## Typical workflows

### First run

```cmd
cd /d C:\Repotfg\AIGateway
docker compose up -d --build --wait
curl.exe -sS http://localhost:8000/health
```

Expected: `{"status":"ok"}`.

### Start again on another day

```cmd
docker compose up -d --wait
```

### After changing `requirements.txt` or the `Dockerfile`

```cmd
docker compose up -d --build --wait
```

### After changing Python code only

```cmd
docker compose restart
```

### Check the logs

```cmd
docker compose logs -f gateway
```

### Stop

```cmd
docker compose down
```

## Verify it works

| Check | Command | Expected result |
|---|---|---|
| Docker is alive | `docker info` | Server version printed. |
| Compose is valid | `docker compose config --quiet` | No output. |
| Only one service | `docker compose config --services` | `gateway` |
| Container is healthy | `docker compose ps` | `Up ... (healthy)`, port `8000` mapped. |
| API is alive | `curl.exe -sS http://localhost:8000/health` | `{"status":"ok"}` |

> **About `/v1/chat/completions`:** `main.py` still proxies this endpoint to Ollama.
> This Docker setup does **not** start Ollama, so the endpoint returns `502`.
> That is expected and `main.py` is intentionally left unchanged.

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `cannot connect to the Docker daemon` | Docker Desktop is not running. Open it, then `docker info`. |
| `Docker Desktop is manually paused` | Unpause it from Docker Desktop, or run `docker desktop restart`. |
| `no configuration file provided: not found` | You are not in the repository root. `cd /d C:\Repotfg\AIGateway`. |
| `Bind for 0.0.0.0:8000 failed: port is already allocated` | Port 8000 is in use. Stop the other process or change the host port in `docker-compose.yml`. |
| Changes to Python code do not appear | Restart: `docker compose restart`. If you changed dependencies, rebuild: `docker compose up -d --build`. |
| `502` on `/v1/chat/completions` | No Ollama/LLM backend. Out of scope for this Docker setup. |
| Container exits immediately | Check the logs: `docker compose logs --tail=100 gateway`. |

## Notes

- Everything here is on the **`feat/docker`** branch. `main` is untouched.
- There is **no `.env` file and no secret** to configure.
- The container runs as a non-root user (see `gateway/Dockerfile`).
