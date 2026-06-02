# AI-Based Career Guidance System (FastAPI + MySQL)

Minimal prototype backend for the AI-Based Career Guidance System.

Quick start (local, no Docker):

1. Install MySQL locally (MySQL 8 recommended) and create a database and user. Example (MySQL shell):

```sql
CREATE DATABASE careerguide;
CREATE USER 'user'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON careerguide.* TO 'user'@'localhost';
FLUSH PRIVILEGES;
```

2. Copy `.env.example` to `.env` and update `DATABASE_URL` if needed. Example value:

```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/careerguide
```

If you want OTP email delivery, also add SMTP settings:

```
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=your-email@example.com
SMTP_PASSWORD=your-email-password
SMTP_FROM=your-email@example.com
```

3. Create and activate a virtual environment, then install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

4. Start the API server locally:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

API endpoints:
- `POST /recommend` — submit a student profile and get career recommendations.

Notes:
- The recommender here is a simple rule-based prototype. You can extend `app/recommender.py` to use ML models or external APIs.
- DB connection uses `DATABASE_URL` from `.env`.
