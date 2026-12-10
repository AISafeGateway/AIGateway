# Docker guide — AI Firewall gateway

**Branch:** `feat/docker` (not `main`).
**One command to start everything:** `docker compose up` (recommended first run: `docker compose up -d --build --wait`).
**Scope:** FastAPI `gateway` + **uvicorn**, installing `gateway/requirements.txt` inside the image.
**No Ollama**, no database, no extra services, no secrets. Future services will be added later.
**Supported systems:** Linux (Docker Engine) and Windows (Docker Desktop + WSL 2). Every command below is given for both.

## 1. Install Docker

### Windows 10/11 — Docker Desktop

Requirements: Windows 10 64-bit 22H2+ or Windows 11, virtualization enabled in the BIOS, and WSL 2.

```powershell
# 1. Install WSL 2 (once, in an elevated PowerShell; reboot if asked)
wsl --install

# 2. Install Docker Desktop (pick one)
winget install -e --id Docker.DockerDesktop
# or, with Chocolatey:
choco install docker-desktop -y

# 3. Start Docker Desktop and check the engine
Start-Process "C:\Program Files\Docker\Docker\Docker Desktop.exe"
docker version
```

You can also download the installer from <https://www.docker.com/products/docker-desktop/> and run it.

Make sure Docker Desktop uses the WSL 2 backend: **Settings → General → Use the WSL 2 based engine**.

### Linux — Docker Engine (Ubuntu / Debian)

```bash
# 1. Remove old packages (ignore errors if none are installed)
sudo apt-get remove docker docker-engine docker.io containerd runc

# 2. Install prerequisites
sudo apt-get update
sudo apt-get install -y ca-certificates curl gnupg

# 3. Add Docker's GPG key
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL "https://download.docker.com/linux/$(. /etc/os-release && echo $ID)/gpg" -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# 4. Add the Docker repository
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/$(. /etc/os-release && echo $ID) $(. /etc/os-release && echo $VERSION_CODENAME) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# 5. Install Docker Engine, Buildx and the Compose plugin
sudo apt-get update
sudo apt-get install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# 6. Enable and start the service
sudo systemctl enable --now docker

# 7. Optional: use docker without sudo (log out and back in afterwards)
sudo usermod -aG docker $USER
```

Other distributions:

| Distribution | Install commands |
|---|---|
| Fedora | `sudo dnf -y install dnf-plugins-core` then `sudo dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo` then `sudo dnf -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin` then `sudo systemctl enable --now docker` |
| Arch | `sudo pacman -Syu docker docker-compose` then `sudo systemctl enable --now docker` |

For any other distribution, follow the official instructions: <https://docs.docker.com/engine/install/>.

> Windows without Docker Desktop: install Ubuntu in WSL 2 and run the Linux steps above inside WSL 2.

### Check the installation (both systems)

```bash
# Linux
docker version
docker compose version
docker run --rm hello-world

# Windows (PowerShell)
docker version
docker compose version
docker run --rm hello-world
```

## 2. Requirements (first run)

- **Docker installed and running.** On Linux the `docker` service must be started; on Windows Docker Desktop must be running.
- **Internet on first run** (pull the `python:3.12-slim` image and `pip install -r requirements.txt`). Once the image is built, `docker compose up` just starts the container.
- **Git** installed (Linux: your package manager; Windows: [Git for Windows](https://git-scm.com/download/win)).
- **Code cloned** and commands run from the repository root.
- **Linux:** if you did not run step 7 of the installation, prefix every `docker` command with `sudo` (or add your user to the `docker` group).
- **Windows PowerShell:** use **`curl.exe`**, not `curl` (`curl` is an alias for `Invoke-WebRequest`). In `cmd.exe`, plain `curl` works.

## 3. Commands

All `docker`/`docker compose` commands are the same on both systems. Only navigation, service management and HTTP checks differ.

| Task | Linux | Windows |
|---|---|---|
| Clone the repo | `git clone https://github.com/AISafeGateway/AIGateway.git` | `git clone https://github.com/AISafeGateway/AIGateway.git` |
| Go to the repo | `cd ~/AIGateway` | PowerShell: `Set-Location C:\ruta\AIGateway`<br>`cmd.exe`: `cd /d C:\ruta\AIGateway` |
| Check the **daemon** | `docker info` (or `sudo docker info`) | `docker info` |
| Client + server versions | `docker version` | `docker version` |
| Engine / service status | `sudo systemctl status docker` | `docker desktop status` |
| Restart the engine | `sudo systemctl restart docker` | `docker desktop restart` |
| Validate `docker-compose.yml` | `docker compose config` | `docker compose config` |
| List compose services | `docker compose config --services` | `docker compose config --services` |
| Build the `gateway` image | `docker compose build` | `docker compose build` |
| Clean rebuild (no cache) | `docker compose build --no-cache` | `docker compose build --no-cache` |
| Start in the foreground | `docker compose up` | `docker compose up` |
| Start in the background | `docker compose up -d` | `docker compose up -d` |
| Rebuild + start | `docker compose up --build` | `docker compose up --build` |
| Recommended first run | `docker compose up -d --build --wait` | `docker compose up -d --build --wait` |
| Container status | `docker compose ps` | `docker compose ps` |
| Status incl. stopped | `docker compose ps -a` | `docker compose ps -a` |
| Follow logs | `docker compose logs -f gateway` | `docker compose logs -f gateway` |
| Last 100 log lines | `docker compose logs --tail=100 gateway` | `docker compose logs --tail=100 gateway` |
| Shell inside the container | `docker compose exec gateway sh` | `docker compose exec gateway sh` |
| Restart the service | `docker compose restart` | `docker compose restart` |
| Stop + remove container/network | `docker compose down` | `docker compose down` |
| Stop + remove volumes | `docker compose down -v` | `docker compose down -v` |
| List local images | `docker image ls` | `docker image ls` |

## 4. Verify it works

### Health — FastAPI `gateway` (`localhost:8000`)

**Linux:**

```bash
curl -sS http://localhost:8000/health
```

**Windows (PowerShell):**

```powershell
curl.exe -sS http://localhost:8000/health
```

**Windows (`cmd.exe`):**

```bat
curl -sS http://localhost:8000/health
```

Expected response: `{"status":"ok"}`.

| Part | What it does |
|---|---|
| `curl` / `curl.exe` | Real curl. In PowerShell use `curl.exe`, because `curl` is `Invoke-WebRequest`. |
| `-sS` | Silent + show errors. |
| `http://localhost:8000/health` | **FastAPI `GET /health`.** |
| Returns | `{"status":"ok"}`. |

> **Note:** `POST /v1/chat/completions` exists in `main.py` but proxies to Ollama. This Docker setup does **not** start Ollama, so that endpoint returns `502` until an LLM backend is added. `main.py` is intentionally left unchanged.

## 5. Common gotchas

| Symptom | Linux fix | Windows fix |
|---|---|---|
| `cannot connect to the Docker daemon` | `sudo systemctl start docker` then `docker info` | Open Docker Desktop, then `docker info` |
| `Docker Desktop is manually paused` | Not applicable (Docker Engine) | Unpause from the whale menu or run `docker desktop restart` |
| `permission denied ... /var/run/docker.sock` | `sudo usermod -aG docker $USER`, then log out and back in | Not applicable (Docker Desktop) |
| `docker: command not found` | Reinstall Docker Engine; check `PATH` | Close and reopen the terminal; reinstall Docker Desktop |
| `no configuration file provided: not found` | Not in the repo root: `cd ~/AIGateway` | Not in the repo root: `Set-Location C:\ruta\AIGateway` |
| `Bind for 0.0.0.0:8000 failed: port is already allocated` | Find the process: `sudo ss -ltnp \| grep :8000` | Find the process: `netstat -ano \| findstr :8000` |
| Changes to `gateway/` do not appear | Rebuild: `docker compose up --build` | Rebuild: `docker compose up --build` |
| `502` on `/v1/chat/completions` | No Ollama/LLM backend; out of scope | No Ollama/LLM backend; out of scope |
| Container exits immediately | `docker compose logs --tail=100 gateway` | `docker compose logs --tail=100 gateway` |

## 6. Stop

**Linux and Windows** use the same commands:

```bash
docker compose down          # stop
docker compose down -v       # stop + remove volumes (none today)
```

## 7. Status notes (honest)

- **Nothing in `main`.** Everything is on **`feat/docker`**.
- `docker compose up --build --wait` starts FastAPI + uvicorn on port `8000`; `GET /health` has been verified locally on **Windows + Docker Desktop**. A clean-machine test on **Linux** is still pending.
- **Internet + Docker required on first run.**
