# AlphaMandi (XYZ Mandi) Fullstack

Mandi price comparison for West Bengal crops: a static HTML/CSS/JS frontend and a Flask + PostgreSQL backend.

## Project structure

```text
Algorythm26_TeamAlpha-main/
├── README.md
├── index.html
├── assets/
│   ├── css/styles.css
│   └── js/
│       ├── app.js
│       └── config.js        # API base URL (local vs deployed)
└── backend/
    ├── app.py               # Flask API
    ├── db.py                # PostgreSQL (Aiven) connection
    ├── schema.sql
    ├── seed_db.py           # drops + recreates tables, loads demo data
    ├── wsgi_app.py          # optional, only for PythonAnywhere-style hosts
    ├── ca.pem               # Aiven CA certificate (public)
    ├── requirements.txt
    └── .env.example
```

## Tech stack

* **Frontend:** HTML, Tailwind (CDN), vanilla JavaScript
* **Backend:** Python, Flask, Flask-Cors, gunicorn
* **Database:** PostgreSQL (Aiven), via `psycopg2`

## Run locally

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then fill in DATABASE_URL and SECRET_KEY
python seed_db.py               # WARNING: drops and recreates all tables
python app.py                   # http://127.0.0.1:5000
```

### Frontend
From the project root:
```bash
python -m http.server 5500
```
Open http://localhost:5500. `config.js` automatically uses `http://127.0.0.1:5000/api` on localhost.

## Environment variables (backend)

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string |
| `AIVEN_CA_CERT_PATH` | Path to the CA cert (default `ca.pem`) |
| `SECRET_KEY` | Signs login tokens (required) |
| `ALLOWED_ORIGINS` | Comma-separated frontend origins allowed by CORS, e.g. `https://yourapp.vercel.app,http://localhost:5500` (no trailing slash or path) |

Never commit a real `.env`.

## Deployment

**Backend (Render):**
* Root directory: `backend`
* Build command: `pip install -r requirements.txt`
* Start command: `gunicorn app:app`
* Set the environment variables above. Include your Vercel URL in `ALLOWED_ORIGINS`.
* Check `https://<your-service>.onrender.com/api/health` after deploying. The free tier sleeps, so the first request can take up to a minute.

**Frontend (Vercel):**
* Deploy the project root (where `index.html` is). Framework preset: **Other**, no build command, no output directory.
* If the backend URL changes, update it in `assets/js/config.js`.

## Demo accounts

`farmer@xyzmandi.demo`, `trader@xyzmandi.demo`, `admin@xyzmandi.demo`, all with password `Demo@123` (set `DEMO_PASSWORD` before seeding to change it). Do not use real data with these accounts.
