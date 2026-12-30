#!/usr/bin/env bash
set -euo pipefail

ROOT="Agentic_Debugger"
mkdir -p "${ROOT}"/{app,evals,fixtures/{repo,docs,sql},ui}

touch "${ROOT}"/{README.md,pyproject.toml,.env.example,.gitignore,docker-compose.yml}
touch "${ROOT}"/app/{__init__.py,main.py,config.py,schemas.py,state.py,nodes.py,tools.py,ingest.py,memory.py}
touch "${ROOT}"/evals/{golden_cases.jsonl,run_eval.py}
touch "${ROOT}"/fixtures/{repo,docs}/.gitkeep
touch "${ROOT}"/fixtures/sql/{schema.sql,seed.sql}
touch "${ROOT}"/ui/app.py

cat << 'EOF' > "${ROOT}/.gitignore"
__pycache__/
*.py[cod]
.env
.venv/
.pytest_cache/
.ruff_cache/
.DS_Store
EOF

cat << 'EOF' > "${ROOT}/.env.example"
OPENAI_API_KEY=
MODEL_NAME=gpt-4o-mini
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=
LANGCHAIN_PROJECT=agentic-debugger
QDRANT_URL=http://localhost:6333
EMBEDDING_MODEL=BAAI/bge-m3
POSTGRES_URI=postgresql://postgres:postgres@localhost:5432/agentic_debugger
READONLY_DB_URI=postgresql://readonly_user:readonly_pass@localhost:5432/target_app
EOF

command -v code >/dev/null 2>&1 && code "${ROOT}"
echo "Created lean structure in ./${ROOT}"
