# AI Firewall

A security gateway for applications that use large language models (LLMs).

> **Status: under development.** Final project (TFG) of the Higher Vocational Diploma in Multiplatform Application Development (DAM).  
> **Current: v0.0.1 Gateway Skeleton implemented** — OpenAI-compatible proxy, health check, validation, error handling, test suite, CI/CD, containerized deployment.  
> **v0.1 (MVP complete) in progress** — see roadmap below.

## What is it?

AI Firewall is a Python gateway that sits between an application and the language model it uses. It analyzes every request and every response, allows, masks or blocks them according to a set of policies, and logs each event for auditing.

It exposes an OpenAI-compatible API, so an existing application can be protected by changing only its target address (`base_url`).

## What problem does it solve?

Companies are adopting AI assistants, and with them come the risks listed in the [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/):

- Prompt injection (direct and indirect).
- Leakage of personal or confidential data.
- Extraction of the model's internal instructions.
- Agents performing unauthorized actions.
- Lack of traceability.

## Current Implementation (v0.0.1 — Gateway Skeleton)

✅ **Implemented in this repository:**

| Component               | Description                                                                                     |
| ----------------------- | ----------------------------------------------------------------------------------------------- |
| **Gateway proxy**       | OpenAI-compatible `POST /v1/chat/completions` → forwards to Ollama                              |
| **Health check**        | `GET /health` returns `{"status": "ok"}`                                                        |
| **Request validation**  | Pydantic models (`PromptMessage`, `PromptModel`) with `extra="allow"` for forward-compatibility |
| **Environment config**  | `MODEL` and `OLLAMA_URL` via `.env`, fail-fast startup validation                               |
| **Error handling**      | 503 (connection), 504 (timeout), 502 (upstream/404) with semantic messages                      |
| **Test suite**          | 14 tests: health, config, validation (422), proxy (success, 503, 504, 502, 404, extra fields)   |
| **CI/CD**               | GitHub Actions runs pytest on every PR and push to `main`                                       |
| **Docker**              | `Dockerfile`, `docker-compose.yml`, multi-platform guide (Linux/Windows/macOS)                  |
| **Technical decisions** | Documented in `docs/decisions/` (visual style, palette, accessibility)                          |

🚧 **In progress (v0.1 — MVP):**

| Component | Status |
|-----------|--------|
| Block response contract (allow/mask/block) | Pending |
| Rules layer (detection rules) | Pending |
| Sensitive data layer (PII masking) | Pending |
| Event logging (DynamoDB Local) | Pending |
| Dataset & metrics script (red teaming) | Pending |
| Minimal chat with ON/OFF firewall switch | Pending |

## Roadmap

| Version | Content | Status |
|---------|---------|--------|
| v0.0.1 | Gateway skeleton: proxy, health, validation, errors, tests, CI, Docker | **Done** |
| v0.1 (MVP) | Block contract, rules layer, sensitive data layer, event logging, metrics, minimal chat | In progress |
| v0.2 | Output filter and risk score | Pending |
| v0.3 | RAG with role-based permissions | Pending |
| v0.4 | AI classifier for prompt injection | Pending |
| v0.5 | Web dashboard and role-based login | Pending |
| v0.6 | AWS deployment with Terraform | Pending |

## Repository structure

```
ai-firewall/
├── gateway/                    # ✅ API and detection layers
│   ├── app/                    # main.py, requirements.txt, .env.example
│   ├── tests/                  # 5 test modules, 14 tests
│   ├── Dockerfile              # ✅ Multi-stage build (python:3.12-slim)
│   ├── .dockerignore           # ✅
│   └── docker-compose.yml      # ✅ (in repo root)
├── rag/                        # 📁 Placeholder — Assistant and permissions (v0.3)
├── redteam/                    # 📁 Placeholder — Attacks and metrics (v0.2)
├── web/                        # 📁 Placeholder — Chat and dashboard (v0.5)
├── infra/                      # 📁 Placeholder — Terraform (v0.6)
└── docs/                       # ✅ Project documentation
    ├── decisions/              # 001-visual-style.md + assets/design
    ├── meeting-notes/          # 4 MD files (Oct-Nov 2026), TEMPLATE-meeting-notes.md
    ├── presentations/          # 3 PDFs (palettes, overview, getting started)
    ├── project-proposal/       # TFG proposal PDF
    └── guides/                 # Docker setup guide
```

## Documentation

All project documentation is in [`docs/`](docs/):

- [`docs/decisions/`](docs/decisions/): technical decisions (visual style, palette, layout, accessibility)
- [`docs/meeting-notes/`](docs/meeting-notes/): meeting notes (4 MD files for 2026-10-25, 2026-11-02, 2026-11-15, 2026-11-28; template for future notes)
- [`docs/presentations/`](docs/presentations/): team presentations (PDFs)
- [`docs/project-proposal/`](docs/project-proposal/): submitted project proposal (PDF)
- [`docs/guides/`](docs/guides/): Docker setup guide (docksteps.md, infodocker.md)

To contribute (branches, commits and Pull Requests), read [`CONTRIBUTING.md`](CONTRIBUTING.md).

## How to run it (Docker — recommended)

### Prerequisites

- **Docker** installed and running:
  - **Linux:** [Docker Engine](https://docs.docker.com/engine/install/) + [Compose plugin](https://docs.docker.com/compose/install/linux/)
  - **macOS:** [Docker Desktop](https://docs.docker.com/desktop/install/mac-install/)
  - **Windows:** [Docker Desktop](https://docs.docker.com/desktop/install/windows-install/) (requires WSL 2)
- **Internet** on first run (pull base image, install dependencies)
- **Git** to clone the repository

### Linux

```bash
# 1. Install Docker Engine + Compose plugin (Ubuntu/Debian)
# See: https://docs.docker.com/engine/install/ubuntu/
#      https://docs.docker.com/compose/install/linux/

# 2. Clone and start
git clone https://github.com/AISafeGateway/AIGateway.git
cd AIGateway
docker compose up -d --build --wait

# 3. Verify
curl -sS http://localhost:8000/health
# → {"status":"ok"}
```

> **Note:** If you didn't add your user to the `docker` group, prefix commands with `sudo`.

### macOS

```bash
# 1. Install Docker Desktop
# See: https://docs.docker.com/desktop/install/mac-install/

# 2. Clone and start
git clone https://github.com/AISafeGateway/AIGateway.git
cd AIGateway
docker compose up -d --build --wait

# 3. Verify
curl -sS http://localhost:8000/health
# → {"status":"ok"}
```

### Windows (PowerShell)

```powershell
# 1. Install Docker Desktop (WSL 2 backend)
# See: https://docs.docker.com/desktop/install/windows-install/

# 2. Clone and start
git clone https://github.com/AISafeGateway/AIGateway.git
cd AIGateway
docker compose up -d --build --wait

# 3. Verify (use curl.exe, not curl)
curl.exe -sS http://localhost:8000/health
# → {"status":"ok"}
```

> **Windows tip:** In PowerShell, `curl` is an alias for `Invoke-WebRequest`. Use `curl.exe` for the real curl.

### Common commands (all platforms)

| Task | Command |
|------|---------|
| Start in background | `docker compose up -d` |
| Rebuild + start | `docker compose up -d --build` |
| Rebuild + start + wait for healthy | `docker compose up -d --build --wait` |
| Check status | `docker compose ps` |
| Follow logs | `docker compose logs -f gateway` |
| Stop | `docker compose down` |
| Stop + remove volumes | `docker compose down -v` |

### Verify it works

**Prerequisite:** Ollama running on the host and accessible from the container:
```bash
# On the host (Linux/macOS/Windows):
OLLAMA_HOST=0.0.0.0:11434 ollama serve
# In another terminal, pull the model:
ollama pull llama3.2:3b
```

**Linux / macOS:**
```bash
# Health check
curl -sS http://localhost:8000/health
# → {"status":"ok"}

# Test proxy
curl -sS -X POST http://localhost:8000/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "test", "messages": [{"role": "user", "content": "Hello"}]}'
```

**Windows (PowerShell):**
```powershell
# Health check
curl.exe -sS http://localhost:8000/health
# → {"status":"ok"}

# Test proxy
curl.exe -sS -X POST http://localhost:8000/v1/chat/completions `
  -H "Content-Type: application/json" `
  -d '{"model": "test", "messages": [{"role": "user", "content": "Hello"}]}'
```

> **Note:** This Docker setup runs only the gateway. `POST /v1/chat/completions` proxies to Ollama (configured via `OLLAMA_URL` env var, default `http://host.docker.internal:11434`). Ollama is **not** started by this compose file — run it separately on your host with `OLLAMA_HOST=0.0.0.0:11434` so the container can reach it.

See [`docs/guides/docksteps.md`](docs/guides/docksteps.md) for detailed installation steps, troubleshooting, and command reference.

## Team

| Member | Role |
|---|---|
| Lucía Anguita Luna | Team Lead |
| Liam Bezanilla Alonso | Technical architecture, AI and security |
| Alexandru Ilie Gabriel | Data, testing and deployment |

## Responsible use

This project is educational. All test attacks target only the project's own system, and only fictional data is used.

## License

Licensed under the [Apache License, Version 2.0](LICENSE). See the [NOTICE](NOTICE) file for copyright information.