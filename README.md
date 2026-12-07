# job-feed-starter (Backend Track)

A small Python job feed that cleans `data/jobs.json` (325 fictional posts) into a deduped fresher feed and exposes `GET /jobs`.

## Run Tests
```bash
pip install -r requirements.txt
python -m pytest -q
```

## Run API Locally
```bash
python -m uvicorn app:app --reload
```
Then open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst` (or `/docs` for Swagger UI).
