# AI Resume Analyzer

AI Resume Analyzer compares a candidate resume with a job description using Google Gemini API (`gemini-2.5-flash`) and Pydantic Structured Outputs. It returns a match percentage, matched skills, missing skills, and a short fit/improvement summary.

## Stack

- FastAPI, SQLAlchemy, PostgreSQL, JWT authentication
- Google `google-genai` SDK and Pydantic structured responses
- React and Vite
- Pytest

## Local setup

Prerequisites: Python 3.12, Node.js/npm, PostgreSQL, and a Google Gemini API key.

1. Create the environment and install backend dependencies:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env`, then set:

   ```dotenv
   DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/job_resume_matcher
   JWT_SECRET_KEY=replace-with-a-long-random-secret
   GEMINI_API_KEY=your-gemini-api-key
   ```

3. Apply database migrations:

   ```powershell
   alembic upgrade head
   ```

4. Install frontend dependencies:

   ```powershell
   cd frontend
   npm install
   cd ..
   ```

5. Start the backend:

   ```powershell
   python run.py
   ```

   This starts FastAPI at `http://127.0.0.1:8000`.

6. Start the frontend in a second terminal:

   ```powershell
   cd frontend
   npm run dev
   ```

   Open `http://localhost:5173` or `http://127.0.0.1:5173`.

The frontend defaults to `http://127.0.0.1:8000`. Override it with `VITE_API_URL` in `frontend/.env`.

## Tests

```powershell
python -m pytest -q
```

The Gemini unit test mocks `genai.Client`, so it does not make a real API request.

## GitHub

Check status and stage only intended files:

```powershell
git status
git add .
git commit -m "Upgrade to AI Resume Analyzer"
git push
```

If needed, set the remote and upstream branch:

```powershell
git remote add origin <repository-url>
git branch -M main
git push -u origin main
```

Never commit `.env`, database dumps, uploaded resumes, virtual environments, Python caches, or frontend dependencies.
