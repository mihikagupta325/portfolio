"""Turns the data in projects.py into the finished portfolio page (one HTML document)."""
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from .projects import PROJECTS

TEMPLATES = Path(__file__).parent / "templates"


def media_kind(file):
    if file.startswith("yt:"):
        return "youtube"
    if file.endswith(".mp4"):
        return "video"
    return "image"


def poster(file):
    """The still image shown for a video (each video has a matching _poster.jpg)."""
    return file[:-4] + "_poster.jpg" if file.endswith(".mp4") else file


def build_site(static_prefix="app/static/"):
    """Render the whole site. `static_prefix` is where the files in static/ are served from."""
    env = Environment(loader=FileSystemLoader(TEMPLATES), autoescape=select_autoescape(["html"]))

    def url_for(endpoint, **kw):
        if endpoint == "static":
            return static_prefix + kw["filename"]
        if endpoint == "project":
            return "#" + kw["project_id"]
        return ""  # home

    env.globals.update(
        url_for=url_for,
        media_kind=media_kind,
        poster=poster,
        asset=lambda f: static_prefix + f,
        static=static_prefix,
    )

    pages = []
    for p in PROJECTS:
        sections = [
            {**s, "media": [m for m in p["media"] if m["section"] == s["heading"]]}
            for s in p["sections"]
        ]
        gallery = [m for m in p["media"] if m["section"] is None]
        pages.append((p, sections, gallery))

    return env.get_template("site.html").render(cards=PROJECTS, pages=pages)
