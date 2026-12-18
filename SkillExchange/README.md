# SkillExchange

AI-assisted portfolio rebuild from scratch. Local demo using Python 3.11+, Flask and browser JavaScript. Use fictional data. Keep this development server on localhost.

## Run

Extract the archive and open a terminal beside app.py. Create a virtual environment using python -m venv .venv and activate it with source .venv/bin/activate on macOS/Linux or .venv\Scripts\activate.bat in Windows Command Prompt.

    python -m pip install -r requirements.txt
    python -m unittest
    python app.py

Press Ctrl+C to stop. Set APP_SECRET to a persistent random value in your environment to preserve signed sessions between restarts. Otherwise restarting invalidates sessions. Never commit secrets or database files.

Open http://127.0.0.1:5051 in two separate browser profiles. Register two demo users. Set one to teach Python and learn SQL and the other to teach SQL and learn Python. Save both and refresh to see the reciprocal match. Filter peers by name or skill, send a message, then refresh the recipient's page to see the conversation. Messages are stored in plain text. Use test accounts only.

Each user offers one skill and requests one. Case-insensitive exact matches score one point in each direction. Mutual matches appear first.

SQLite creates skills.db automatically. For MySQL 8, create an empty database and set DATABASE_URL to mysql+pymysql://USER:PASSWORD@localhost/skills?charset=utf8mb4 before starting. URL-encode credential characters and grant table creation and data access only in that database. The test suite always uses in-memory SQLite.
