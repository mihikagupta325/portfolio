# Mihika Gupta — Portfolio (Flask)

My engineering portfolio as a Python web app.

## Run it on your computer

```bash
cd portfolio-app
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## How it's organized

```
app.py            the web app: the home page (/) and one page per project (/projects/<id>)
projects.py       ALL the project content: titles, writeups, photos, captions, card order
templates/
  base.html       page shell: fonts, styles, nav bar, contact footer
  home.html       cover, About Me, the project cards, Resume
  project.html    a single project page
  _card.html      one project card on the home page
  _figure.html    one polaroid photo/video with its caption
static/           every image, video, and the resume PDF
```

## Common edits

- **Change a project's text:** edit it in `projects.py`.
- **Add a photo:** put the file in `static/`, then add
  `{"file": "my_photo.jpg", "caption": "What it shows", "section": "My role"}`
  to that project's `media` list. `section` is the heading it goes under
  (or `None` for the gallery at the bottom).
- **Add a video:** same as a photo, with an `.mp4` file plus a still frame saved
  as `<name>_poster.jpg` next to it.
- **Add a project:** copy one of the dicts in `PROJECTS` and change the `id`.
- **Reorder the cards:** reorder the `PROJECTS` list.
- **About Me, cover, or resume:** edit `templates/home.html`.

## Put it online

It's ready for hosts that run Python, like Render, Railway or PythonAnywhere.

**Render (free tier):** push this folder to a GitHub repo, then on render.com
create a new **Web Service** from that repo with

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Render gives you a public URL, and you can connect a custom domain in its settings.
