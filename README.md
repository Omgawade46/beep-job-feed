# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

## Run

```bash
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

Open http://127.0.0.1:8000 for the fresher feed. The API is `GET /jobs?city=Pune&q=analyst`.

Netlify publishes the `static` folder. `netlify.toml` copies `data/jobs.json` there, and the page filters that file in the browser.
