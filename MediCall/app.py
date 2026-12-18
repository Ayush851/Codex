import os
import secrets
from flask import Flask, session, request, render_template, redirect, flash, abort

app = Flask(__name__)
app.secret_key = os.getenv("APP_SECRET") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_SAMESITE="Lax", MAX_CONTENT_LENGTH=16384)


@app.before_request
def protect():
    session.setdefault("csrf", secrets.token_hex(24))
    if request.method == "POST" and request.form.get("csrf") != session["csrf"]:
        abort(403)

import sqlite3
from datetime import date, timedelta
from pathlib import Path

db = os.getenv("MED_DB", str(Path(__file__).with_name("demo.db")))
with sqlite3.connect(db) as conn:
    conn.execute("""CREATE TABLE IF NOT EXISTS requests(
        id INTEGER PRIMARY KEY, owner TEXT, item TEXT, slot TEXT,
        UNIQUE(item, slot))""")

clinics = ["General care", "Dental care", "Eye care"]
products = ["Demo medicine A", "Demo medicine B"]


@app.route("/", methods=["GET", "POST"])
def home():
    owner = session.setdefault("owner", secrets.token_hex(16))
    slots = [f"{date.today()+timedelta(days=d)} · {time}"
             for d in range(1, 8) for time in ("10:00", "14:00", "16:00")]
    with sqlite3.connect(db) as con:
        if request.method == "POST":
            item = request.form.get("item")
            slot = request.form.get("slot") if item in clinics else None
            if "cancel" in request.form:
                con.execute("DELETE FROM requests WHERE id=? AND owner=?",
                            (request.form["cancel"], owner))
                flash("Your demo list has been updated.")
            elif item in products or (item in clinics and slot in slots):
                try:
                    con.execute("INSERT INTO requests(owner,item,slot) VALUES(?,?,?)",
                                (owner, item, slot))
                    flash(f"Demo confirmed · {item} · {slot or '1 pack'}")
                except sqlite3.IntegrityError:
                    flash("That time is taken. Choose another slot.")
            else:
                abort(400)
            return redirect("/")
        rows = con.execute("SELECT id,item,slot FROM requests WHERE owner=? ORDER BY id DESC",
                           (owner,)).fetchall()
    return render_template("home.html", brand="MediCall", accent="#00685c",
                           clinics=clinics, products=products, slots=slots, rows=rows)


if __name__ == "__main__":
    app.run(port=5050)
