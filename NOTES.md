**What broke**
- `normalize_city` used case-sensitive alias lookup (`"Bangalore"` missed `"bangalore"`).
- `min_years` returned `nums[-1]` (max) instead of min, dropping `"0-2 yrs"` and `"1-3 years"` freshers.
- `dedupe` matched `(company, title, city)` case-sensitively, keeping duplicate/tracking-param posts.
**What I changed**
- Fixed `jobfeed/feed.py` (keeping all signatures & `tests/test_feed.py` untouched) and added `search()` sorted newest first.
- Exposed `GET /jobs?city=...&q=...` via FastAPI in `app.py` with `requirements.txt`, `Procfile`, and 7 new tests.
**What I threw away / limits**
- Skipped Frontend track (1 track only); reads `jobs.json` per request without DB/caching; did not override contradictory titles (`"Senior ..."` marked `"Fresher"`); verified locally, not deployed live yet.
