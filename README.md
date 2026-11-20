# Nexus AI

Nexus AI is an intelligent AI-powered platform built with a high-performance modern stack: **React + TypeScript + Vite** on the frontend, and a modular **Python + FastAPI** service on the backend, prepared for **Google Gemini** LLM orchestration and **AWS** deployment.

---

## 🏛 Architecture Overview

```text
Nexus AI/
├── .gitignore               # Root ignore rules for Python, Node, environment files, and IDEs
├── README.md                # Project documentation and quickstart instructions
├── frontend/                # React + TypeScript single-page application (SPA)
│   ├── src/                 # UI components, pages, styles, and assets
│   ├── public/              # Static assets
│   ├── package.json         # Node dependencies & scripts
│   ├── tsconfig.json        # TypeScript configuration
│   └── vite.config.ts       # Vite bundling and dev server configuration
└── backend/                 # Modular FastAPI REST API service
    ├── .venv/               # Isolated Python virtual environment
    ├── .env.example         # Template for environment configuration
    ├── requirements.txt     # Minimal, pinned Python dependencies
    └── app/
        ├── __init__.py
        ├── main.py          # FastAPI application factory, CORS, lifespan, and root endpoints
        ├── core/            # Global application configuration
        │   ├── __init__.py
        │   └── config.py    # Environment settings via pydantic-settings
        ├── schemas/         # Data validation & serialization models
        │   ├── __init__.py
        │   └── health.py    # Health check Pydantic schemas
        ├── services/        # Business logic & LLM orchestration (Gemini SDK integration)
        │   └── __init__.py
        └── api/             # API routing layer
            ├── __init__.py
            ├── router.py    # Top-level API router aggregator
            └── v1/          # Version 1 API modules
                ├── __init__.py
                └── endpoints/
                    ├── __init__.py
                    └── health.py  # Health check & monitoring endpoint
```

### Architectural Decisions

1. **Decoupled Frontend and Backend**:
   - Enables independent scaling, testing, and continuous deployment.
   - The frontend is a fast client-side bundle served via CDN / S3 + CloudFront on AWS, while FastAPI handles secure backend logic, rate limiting, and API keys.

2. **Modular FastAPI Structure**:
   - `core/config.py`: Uses `pydantic-settings` to parse environment variables from `.env` files into strongly-typed Python attributes with automatic validation.
   - `api/v1/`: Version-namespaced routing (`/api/v1/...`) provides zero-downtime evolution as new features and endpoints are introduced.
   - `services/`: Encapsulates business logic away from the web transport layer. When integrating Google Gemini, API calls and prompt orchestration will live here, keeping HTTP route handlers lean.
   - `schemas/`: Pydantic models validate incoming requests and serialize outgoing responses, automatically generating interactive OpenAPI (Swagger) documentation.

3. **Cloud & Production Readiness**:
   - Dedicated health check endpoints (`/health` and `/api/v1/health`) designed for AWS Application Load Balancers (ALB), AWS ECS task health checks, or AWS App Runner probes.
   - CORS middleware pre-configured to allow secure communication between the local Vite frontend (`localhost:5173`) and FastAPI (`localhost:8000`).

---

## 🚀 Getting Started

### Prerequisites

- **Node.js**: v18.0.0 or later (v20+ recommended)
- **Python**: v3.10 or later (Python 3.13 supported)

---

### 1. Backend Setup (FastAPI)

#### Windows (PowerShell):
```powershell
# Navigate to the backend directory
cd backend

# Create virtual environment (if not already created)
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create your local environment file
Copy-Item .env.example .env

# Start the development server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

#### macOS / Linux:
```bash
# Navigate to the backend directory
cd backend

# Create virtual environment (if not already created)
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create your local environment file
cp .env.example .env

# Start the development server
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

The backend server will run at:
- **API Base URL**: `http://127.0.0.1:8000`
- **Interactive Swagger Docs**: `http://127.0.0.1:8000/docs`
- **ReDoc Documentation**: `http://127.0.0.1:8000/redoc`
- **Health Check**: `http://127.0.0.1:8000/api/v1/health`

---

### 2. Frontend Setup (React + TypeScript + Vite)

Open a second terminal window:

```bash
# Navigate to the frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

The frontend application will run at:
- **Local URL**: `http://localhost:5173`

---

## 🧪 Verifying the Installation

1. **Verify Backend Health**:
   ```bash
   curl http://127.0.0.1:8000/api/v1/health
   ```
   Expected response:
   ```json
   {
     "status": "healthy",
     "app_name": "Nexus AI",
     "environment": "development",
     "version": "0.1.0"
   }
   ```

2. **Verify Frontend Build**:
   ```bash
   cd frontend
   npm run build
   ```
   Ensures TypeScript compilation and asset bundling pass cleanly without errors.

3. **Run Backend Automated Tests**:
   ```bash
   cd backend
   pytest -v
   ```
   Runs test suites for API health endpoints, CORS policy validation, and environment configuration overrides.

---

## 🔒 Security & Environment Variables

- Never commit secrets or `.env` files to git.
- Both the root `.gitignore` and `frontend/.gitignore` exclude `.env`, `node_modules/`, and `.venv/`.
- Use `backend/.env.example` as the canonical template when adding new environment variables (such as `GEMINI_API_KEY`).

