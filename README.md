# Career Insights API 🚀

**AI-powered career analysis engine** — analyze skill gaps, prioritize learning paths, and generate personalized career briefings using your local **Ollama** LLM.

Built with **FastAPI** and designed to run entirely offline with consumer-grade hardware (4 GB VRAM, 16 GB RAM). No cloud dependencies, no API keys, no data leaves your machine.

---

## Features

| Endpoint | Method | Description |
|---|---|---|
| `/api/v1/skill-gap` | `POST` | Compare a CV against target job postings → ranked list of missing skills |
| `/api/v1/skill-gap/form` | `POST` | Same as above but accepts multipart form uploads (Swagger-friendly) |
| `/api/v1/learning-priority` | `POST` | Prioritize missing skills → structured learning plans + portfolio projects |
| `/api/v1/personalized-digest` | `POST` | Generate a daily career briefing tailored to the candidate's profile |
| `/health` | `GET` | Service health check (model, base URL, status) |

---

## Architecture

```
client ──► FastAPI ──► Ollama (local LLM)
               │
               ├── Skill Gap Analysis
               ├── Learning Priority & Project Generation
               └── Personalized Career Briefing
```

All analysis is powered by a single local LLM (`llama3.2:3b-gpu`) running via [Ollama](https://ollama.ai/). No external APIs or data transmission.

### How it works

1. **Skill Gap** — The model receives a CV and job listings, infers which skills the candidate lacks, and returns a ranked list of missing skills.
2. **Learning Priority** — The missing skills are fed back to the model along with the CV to produce a prioritized learning plan with actionable steps, recommended resources, and buildable portfolio projects.
3. **Personalized Digest** — The model analyzes the CV holistically to generate a concise career briefing with industry insights, learning recommendations, and career advice.

---

## Prerequisites

| Requirement | Minimum | Recommended |
|---|---|---|
| GPU VRAM | 4 GB | 6+ GB |
| RAM | 16 GB | 32 GB |
| Python | 3.10+ | 3.12 |
| Ollama | 0.3.0+ | latest |
| Disk Space | 4 GB (model) | — |

> **Note:** `llama3.2:3b-gpu` is optimized for GPU inference and performs well on an NVIDIA GTX 1650 (4 GB). For CPU-only setups, consider `llama3.2:3b` (CPU-optimized variant).

---

## Quick Start

### 1. Install Ollama

[Download Ollama](https://ollama.ai/download) for your platform, then pull the model:

```powershell
ollama pull llama3.2:3b-gpu
```

> **GPU setup on Windows:** Install [CUDA Toolkit](https://developer.nvidia.com/cuda-downloads) and verify with `ollama list`. If the GPU is not detected, ensure your NVIDIA driver is up to date.

### 2. Set up the API

```powershell
# Clone & enter
cd career-insights-api

# Create virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Configure environment
copy .env.example .env
```

### 3. Run

```powershell
# Start Ollama (if not already running)
ollama serve

# Start the API server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open **http://localhost:8000/docs** for the interactive Swagger UI.

---

## Configuration

All settings are managed via environment variables in `.env`:

| Variable | Default | Description |
|---|---|---|
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server address |
| `OLLAMA_MODEL` | `llama3.2:3b-gpu` | Model name for inference |
| `OLLAMA_TIMEOUT_SECONDS` | `180` | Request timeout (increase for slower hardware) |
| `APP_TITLE` | `Career Insights API` | API title (shown in Swagger) |
| `APP_VERSION` | `1.0.0` | API version |

---

## API Usage

### Skill Gap Analysis

Identify skills required by target jobs that are missing or weak on the CV.

```json
POST /api/v1/skill-gap
{
  "jobs": [
    {
      "id": "job-001",
      "site": "linkedin",
      "title": "Senior Python Developer",
      "company": "Acme Corp",
      "description": "Looking for an experienced Python developer with Django, FastAPI, and AWS..."
    }
  ],
  "cv": {
    "$schema": "https://freecv.org/schema/cv/v1.json",
    "basics": { "name": "Jane Doe", "label": "Software Developer", ... },
    "skills": ["JavaScript", "React", "Node.js"],
    ...
  }
}
```

**Response:**
```json
["Python", "Django", "FastAPI", "AWS", "Docker"]
```

> **Tip:** Use `/api/v1/skill-gap/form` in Swagger UI to upload files directly.

### Learning Priority & Portfolio Projects

Generate a prioritized learning plan with concrete steps, resources, and portfolio project ideas.

```json
POST /api/v1/learning-priority
{
  "skill_gap": ["Python", "FastAPI", "AWS"],
  "cv": { ... },
  "jobs": [ ... ]
}
```

**Response:**
```json
{
  "headline": "Bridge Your Backend Gap — From Node.js to Full-Stack Python",
  "cv_strength_tips": [
    "Reframe React SPA experience as frontend specialization",
    "Highlight Node.js API work to show transferable backend skills"
  ],
  "priorities": [
    {
      "rank": 1,
      "skill": "Python",
      "priority_reason": "Required by all target job postings; foundation for Django, FastAPI, and data tooling",
      "estimated_weeks": 4,
      "learning_path": {
        "approach": "course",
        "steps": [
          "Complete 'Python for Everybody' (Coursera) — weeks 1-2",
          "Build a CLI data-processing tool with pandas — week 3",
          "Port an existing Node.js API to Python — week 4"
        ],
        "recommended_resources": [
          { "type": "course", "title": "Python for Everybody", "why": "Best foundation for developers transitioning from other languages" }
        ]
      },
      "portfolio_project": {
        "title": "Personal Dashboard API",
        "description": "A FastAPI service that aggregates personal metrics (fitness, finances, habits) and exposes a REST API + dashboard",
        "tech_stack": ["Python", "FastAPI", "SQLite", "Chart.js"],
        "features": ["REST endpoints with OpenAPI docs", "Data persistence with SQLAlchemy", "Interactive dashboard with Chart.js"],
        "cv_impact": "Demonstrates full-stack Python capability: API design, database modeling, and frontend integration"
      }
    }
  ]
}
```

### Personalized Career Digest

Generate a daily career briefing tailored to the candidate's profile.

```json
POST /api/v1/personalized-digest
{
  "cv": { ... },
  "max_items": 5
}
```

## Example Files

Sample data for testing is included in the `examples/` directory:

| File | Description |
|---|---|
| `examples/cv.json` | Sample CV in FreeCV schema format |
| `examples/jobs.json` | Sample job postings array |
| `examples/sample_request.json` | Combined skill-gap request body |
| `examples/skill_gap_output.json` | Example skill-gap response |
| `examples/skill_gap_request.json` | Example skill-gap request |

---

## Performance Tuning

### First-request latency

The initial request may be slow (30–60 seconds) while the model loads into VRAM. Subsequent requests are significantly faster.

### Timeouts

If requests consistently time out, increase the timeout in `.env`:

```
OLLAMA_TIMEOUT_SECONDS=300
```

### Token limits per endpoint

| Endpoint | `max_tokens` | Purpose |
|---|---|---|
| Skill Gap | 512 | Short JSON array of skill names |
| Learning Priority | 2048 | Complex nested JSON with plans, resources, projects |
| Personalized Digest | 512 | Concise career briefing |

---

## Development

### Project structure

```
career-insights-api/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py             # Environment-based configuration
│   ├── models/               # Pydantic models for CV, jobs, requests
│   ├── routers/              # API route handlers
│   ├── services/             # Business logic & LLM integration
│   │   ├── ollama.py         # Ollama client + JSON extraction
│   │   ├── prompts.py        # System prompts for each endpoint
│   │   ├── skill_gap.py      # Skill gap analysis logic
│   │   ├── learning_priority.py  # Learning priority logic
│   │   ├── personalized_digest.py # Career digest logic
│   │   └── parsers.py        # JSON parsing utilities
├── scripts/                  # Utility scripts for testing
├── examples/                 # Sample data files
├── .env.example              # Environment template
├── requirements.txt          # Python dependencies
└── README.md
```

### Running tests

```powershell
python scripts/test_skill_gap.py
python scripts/test_digest.py
```

---

## License

This project is provided for educational and personal use. No warranty or guarantee of accuracy for career decisions. Always verify AI-generated insights against real job requirements.

---

## Troubleshooting

| Problem | Solution |
|---|---|
| `Failed to reach Ollama` | Ensure `ollama serve` is running and `OLLAMA_BASE_URL` matches |
| `Model not found` | Run `ollama pull llama3.2:3b-gpu` |
| `Could not parse model JSON output` | Usually means the model response was truncated — increase `num_predict` / `max_tokens` in the service file |
| CUDA out of memory | Use a smaller model (`llama3.2:3b` CPU variant) or reduce `num_ctx` in Ollama config |
| Swagger UI not loading | Verify the server is running on the expected port; check for CORS errors in browser console |