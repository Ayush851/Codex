# MediCall

AI-assisted portfolio rebuild from scratch. Local demo using Python 3.11+, Flask and browser JavaScript. Use fictional data. Keep this development server on localhost.

## Run

Extract the archive and open a terminal beside app.py. Create a virtual environment using python -m venv .venv and activate it with source .venv/bin/activate on macOS/Linux or .venv\Scripts\activate.bat in Windows Command Prompt.

    python -m pip install -r requirements.txt
    python -m unittest
    python app.py

Press Ctrl+C to stop. Set APP_SECRET to a persistent random value in your environment to preserve signed sessions between restarts. Otherwise restarting invalidates sessions. Never commit secrets or database files.

Open http://127.0.0.1:5050 and try “dental care” or “medicine B”. Allow microphone access in a browser supporting Web Speech recognition. Audio may be processed remotely. Manual menus work without microphone access. Speech selects a field only. Check the date and time and confirm manually. The read-aloud control uses speech synthesis.

SQLite stores requests in demo.db. Clinic slots use server local time and are unique across sessions. Cancellation is restricted to the originating browser session. Losing the session can leave a reserved slot until the demo database is reset. No real medical services, prescriptions or payments are involved.
