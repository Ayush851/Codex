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

from sqlalchemy import create_engine, text, MetaData, Table, Column, Integer, String, ForeignKey
from sqlalchemy.exc import IntegrityError
from werkzeug.security import generate_password_hash, check_password_hash

engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///skills.db"))
meta = MetaData()
users = Table("members", meta, Column("id", Integer, primary_key=True),
              Column("handle", String(30), unique=True), Column("digest", String(255)),
              Column("teach", String(60)), Column("learn", String(60)))
messages = Table("messages", meta, Column("id", Integer, primary_key=True),
                 Column("sender", Integer, ForeignKey("members.id")),
                 Column("recipient", Integer, ForeignKey("members.id")),
                 Column("body", String(500)))
meta.create_all(engine)


@app.route("/", methods=["GET","POST"])
def index():
    uid = session.get("uid")
    data = {k:v.strip() for k,v in request.form.items()}
    with engine.begin() as con:
        me = con.execute(users.select().where(users.c.id == uid)).first()
        if request.method == "POST":
            action = data.get("action")
            if action == "logout":
                session.clear()
            elif action in ("signup","login"):
                handle = data.get("handle","").lower()
                password = request.form.get("password","")
                if not (3 <= len(handle) <= 30 and handle.isalnum() and 8 <= len(password) <= 128):
                    flash("Use 3–30 letters or digits and an 8–128 character password.")
                elif action == "signup":
                    try:
                        result = con.execute(users.insert().values(handle=handle,
                            digest=generate_password_hash(password),teach="",learn=""))
                        session["uid"] = result.inserted_primary_key[0]
                    except IntegrityError:
                        flash("Choose another username.")
                else:
                    user = con.execute(users.select().where(users.c.handle == handle)).first()
                    if user and check_password_hash(user.digest,password):
                        session["uid"] = user.id
                    else:
                        flash("Check your login details.")
            elif not me:
                abort(403)
            elif action == "save":
                if not all(0 < len(data.get(k,"")) <= 60 for k in ("teach","learn")):
                    abort(400)
                con.execute(users.update().where(users.c.id == uid).values(
                    teach=data["teach"],learn=data["learn"]))
                flash("Skills saved.")
            else:
                abort(400)
            return redirect("/")
        peers = []
        if me:
            peers = con.execute(text("""SELECT id,handle,teach,learn,
                CASE WHEN lower(teach)=lower(:want) AND lower(learn)=lower(:offer) THEN 2
                     WHEN lower(teach)=lower(:want) OR lower(learn)=lower(:offer) THEN 1
                     ELSE 0 END AS score
                FROM members WHERE id<>:uid AND teach<>'' ORDER BY score DESC,handle"""),
                dict(uid=uid,want=me.learn,offer=me.teach)).all()
            contacts = con.execute(text("""SELECT DISTINCT id,handle FROM members
                WHERE id IN (SELECT sender FROM messages WHERE recipient=:u
                UNION SELECT recipient FROM messages WHERE sender=:u)"""),dict(u=uid)).all()
        else:
            contacts = []
    return page(me=me, peers=peers, contacts=contacts, peer=None)


@app.route("/chat/<int:pid>", methods=["GET","POST"])
def chat(pid):
    uid = session.get("uid")
    if not uid or uid == pid:
        abort(403)
    with engine.begin() as con:
        peer = con.execute(users.select().where(users.c.id==pid)).first()
        if not peer:
            abort(404)
        if request.method=="POST":
            body = request.form.get("body","").strip()
            if not 1 <= len(body) <= 500:
                abort(400)
            con.execute(messages.insert().values(sender=uid,recipient=pid,body=body))
            return redirect(request.path)
        rows = con.execute(text("""SELECT sender,body FROM messages
             WHERE (sender=:u AND recipient=:p) OR (sender=:p AND recipient=:u)
             ORDER BY id"""),dict(u=uid,p=pid)).all()
    return page(me=True,peer=peer,rows=rows)


def page(**data):
    return render_template("home.html",brand="Skill Exchange",accent="#563c96",**data)


if __name__=="__main__":
    app.run(port=5051)
