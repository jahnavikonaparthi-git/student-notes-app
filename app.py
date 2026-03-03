from flask import Flask, request, redirect, render_template
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY AUTOINCREMENT, content TEXT)"
    )
    return conn

@app.route("/", methods=["GET", "POST"])
def home():
    conn = get_db()
    cur = conn.cursor()

    if request.method == "POST":
        note = request.form.get("note")
        if note:
            cur.execute("INSERT INTO notes (content) VALUES (?)", (note,))
            conn.commit()
        return redirect("/")

    cur.execute("SELECT content FROM notes")
    notes = cur.fetchall()
    conn.close()

    return render_template("index.html", notes=notes)

if __name__ == "__main__":
    app.run(debug=True)