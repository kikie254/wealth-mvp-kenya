# Wealth MVP Kenya (Minimal runnable)

This is a minimal, runnable MVP for the **AI Personal Wealth Decision System**.
It is intentionally lightweight so you can run it locally quickly.

**How to run (local, no Postgres required):**
```bash
# from the directory containing docker-compose.yml after unzipping
docker-compose up --build
# Backend: http://localhost:8000
# Frontend (static): http://localhost:3000
```

If you don't use Docker, you can run backend manually:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Demo personas are available via `scripts/seed_demo_personas.py` and are seeded into `data/demo_personas.json`.

Uploaded user file included (path): `/mnt/data/wealth optmizaton.txt`
