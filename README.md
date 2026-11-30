# DAYFLOW — Smart Daily Planner & Live Productivity Tracker

**DAYFLOW** is a modern, SaaS-style daily planner and live productivity tracker built with **Python**, **Streamlit**, **SQLAlchemy (SQLite + PostgreSQL)**, **Pandas**, **Plotly**, and **Custom CSS**. Designed with a soft lavender, alabaster white, and pastel palette across both **Lavender Light** and **Midnight Plum Dark** themes, DAYFLOW turns everyday planning into an interactive, data-driven workflow.

---

## ✨ Key Features

- **🏠 Live Dashboard**: Real-time KPI cards (Total, Completed, Pending Tasks, Focus Time, Habit Streak), animated SVG productivity score ring, 7-day productivity pulse chart, and quick-check actions.
- **📅 Daily Planner**: Create, edit, delete, and schedule tasks with priority levels (`High`, `Medium`, `Low`), categories, time slots, estimated minutes, and date-scoped progress tracking.
- **🗂️ Task Manager (Kanban Board)**: Interactive `To-do`, `In Progress`, and `Completed` columns with live search, priority/category/date-scope filters, and one-click stage transitions.
- **🔥 Habit Tracker**: Daily habit check-ins, real current & longest streak calculations, 30-day consistency progress bars, completion log history, and a Plotly calendar heatmap.
- **🎯 Goal Manager**: Daily, Weekly, and Monthly goals with deadlines, numeric/unit progress tracking, quick step controls, and auto-completion status updates.
- **⏱️ Focus Timer (Pomodoro)**: Live countdown timer (`Focus`, `Short Break`, `Long Break`) with Start, Pause, Reset, Complete & Log, task linking, and persistent session history.
- **📊 Productivity Analytics**: Interactive Plotly visualizations (Daily/Weekly/Monthly productivity trends, task category breakdown, habit consistency comparison, and focus vs. break time distribution) computed strictly from database records.
- **📜 History & Archive**: Daily productivity ledger, searchable completed tasks archive with reopen support, and CSV exports.
- **⚙️ Settings & Backups**: Persistent Light/Dark theme switching, configurable Pomodoro & focus targets, full JSON backup export/restore, and one-click portfolio demo data loader.

---

## 🧱 Project Architecture

```text
dayflow/
├── .streamlit/
│   ├── config.toml               # Theme defaults & custom sidebar configuration
│   └── secrets.toml.example      # Template for cloud PostgreSQL secrets
├── assets/
│   ├── logo.svg                  # Custom DAYFLOW vector brand icon
│   └── styles.css                # SaaS CSS design system (Light & Dark themes)
├── database/
│   ├── __init__.py
│   ├── connection.py             # SQLAlchemy engine (SQLite local + PostgreSQL cloud)
│   ├── models.py                 # ORM models (tasks, habits, habit_logs, goals, focus_sessions, settings)
│   ├── repository.py             # Modular CRUD, filtering, export/import repository
│   └── seed.py                   # Optional portfolio demo data generator
├── pages/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── daily_planner.py
│   ├── task_manager.py
│   ├── habit_tracker.py
│   ├── goal_manager.py
│   ├── focus_timer.py
│   ├── analytics.py
│   ├── history.py
│   └── settings.py
├── utilities/
│   ├── __init__.py
│   ├── analytics_engine.py       # Live productivity math, streaks & Plotly chart builders
│   ├── formatters.py             # Safe HTML escaping, duration & date formatters
│   ├── theme.py                  # Light/Dark tokens, CSS injection & UI components
│   └── validators.py             # Input validation rules
├── tests/
│   ├── test_analytics.py
│   ├── test_app_smoke.py
│   ├── test_database.py
│   ├── test_habits_goals.py
│   └── test_validators.py
├── app.py                        # Main Streamlit entrypoint & custom navigation
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Local Setup & Running

### 1. Create a virtual environment & install dependencies

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
# macOS / Linux
# source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Run the application

```bash
streamlit run app.py
```

Open the local URL shown in your terminal (typically `http://localhost:8501`).
On first launch, you can start adding tasks right away or click **✦ Load Portfolio Demo Data** on the Dashboard (or in Settings) to explore populated charts and streaks.

### 3. Run the automated test suite

```bash
pytest -v
```

---

## ☁️ Production Deployment (GitHub + Streamlit Community Cloud)

### Persistent Database Strategy
Local SQLite files (`data/dayflow.db`) work out of the box for local use, but **Streamlit Community Cloud** uses an ephemeral container filesystem that resets on redeploys or sleep cycles.

DAYFLOW handles production persistence cleanly via **`database/connection.py`**:
1. If `DATABASE_URL` is set in environment variables or **Streamlit Secrets**, DAYFLOW automatically connects to your hosted **PostgreSQL** database (such as **[Neon](https://neon.tech)** or **[Supabase](https://supabase.com)**) using SQLAlchemy 2.0 + `psycopg2-binary`.
2. If no `DATABASE_URL` is provided, DAYFLOW seamlessly falls back to local SQLite.
3. **Settings** also includes **Download / Restore Full JSON Backup** so your data remains portable at any time.

### Publish to GitHub

```bash
git init
git add .
git commit -m "feat: build DAYFLOW smart daily planner and live productivity tracker"
git branch -M main
git remote add origin https://github.com/<your-username>/dayflow.git
git push -u origin main
```

### Deploy on Streamlit Community Cloud
1. Provision a free PostgreSQL database on **Neon** or **Supabase** and copy its connection URI.
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **New app**.
3. Select your GitHub repository, branch `main`, and main file path `app.py`.
4. Open **Advanced settings → Secrets** and add:
   ```toml
   DATABASE_URL = "postgresql://USER:PASSWORD@HOST:5432/DATABASE?sslmode=require"
   ```
5. Click **Deploy** — tables are created automatically on startup via SQLAlchemy.

---

## 🛠️ Tech Stack

- **Language**: Python 3.10+
- **Web Framework**: Streamlit
- **Database / ORM**: SQLite (local), PostgreSQL (production), SQLAlchemy 2.0
- **Data & Analytics**: Pandas, Plotly
- **Styling**: Custom CSS + Google Fonts (`Plus Jakarta Sans`, `Inter`, `JetBrains Mono`)
- **Testing**: Pytest + Streamlit `AppTest`
