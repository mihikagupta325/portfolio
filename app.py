"""Mihika Gupta's portfolio as a Flask web app.

Run it locally:
    pip install -r requirements.txt
    python app.py
then open http://127.0.0.1:5000
"""
from flask import Flask, abort, render_template, url_for

from projects import PROJECTS

app = Flask(__name__)
BY_ID = {p["id"]: p for p in PROJECTS}


def media_kind(file):
    if file.startswith("yt:"):
        return "youtube"
    if file.endswith(".mp4"):
        return "video"
    return "image"


def poster(file):
    """The still image shown for a video (videos keep a matching _poster.jpg)."""
    return file[:-4] + "_poster.jpg" if file.endswith(".mp4") else file


@app.context_processor
def helpers():
    return {"media_kind": media_kind, "poster": poster, "asset": lambda f: url_for("static", filename=f)}


@app.route("/")
def home():
    return render_template("home.html", cards=PROJECTS, project_ids=list(BY_ID))


@app.route("/projects/<project_id>")
def project(project_id):
    p = BY_ID.get(project_id)
    if p is None:
        abort(404)
    sections = [
        {**s, "media": [m for m in p["media"] if m["section"] == s["heading"]]}
        for s in p["sections"]
    ]
    gallery = [m for m in p["media"] if m["section"] is None]
    return render_template("project.html", p=p, sections=sections, gallery=gallery)


@app.errorhandler(404)
def not_found(_):
    return render_template("home.html", cards=PROJECTS, project_ids=list(BY_ID)), 404


if __name__ == "__main__":
    app.run(debug=True)
