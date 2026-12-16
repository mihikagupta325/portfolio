# Mihika Gupta — Portfolio (Streamlit)

My engineering portfolio, built in Python and hosted on Streamlit Community Cloud.

## How it works

```
app.py                  the Streamlit app: renders the site and shows it full-screen
portfolio/
  projects.py           ALL the project content: titles, writeups, photos, captions, card order
  render.py             the pipeline: turns projects.py + templates into the finished page
  templates/            the page layout (HTML/CSS) as Jinja templates
static/                 every image, video, and the resume PDF
.streamlit/config.toml  turns on static file serving + dark theme (required!)
requirements.txt        streamlit + jinja2
```

## Run it on your computer

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push this folder to a GitHub repo (make sure `.streamlit/config.toml` is included).
2. Go to share.streamlit.io → **Create app** → pick the repo, branch `main`, main file `app.py`.
3. Deploy. Every push to GitHub redeploys automatically.

## Common edits

- **Change a project's text:** edit `portfolio/projects.py`.
- **Add a photo:** put it in `static/`, then add
  `{"file": "my_photo.jpg", "caption": "What it shows", "section": "My role"}`
  to that project's `media` list (`section` = the heading it goes under, or `None`
  for the gallery at the bottom).
- **Add a video:** same, with an `.mp4` plus a still frame named `<name>_poster.jpg`.
- **Add/reorder projects:** add or reorder dicts in `PROJECTS`.
- **About Me, cover, resume section:** `portfolio/templates/site.html`.
