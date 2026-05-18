# Sorry Meloni 💖

A cute little Streamlit web app — a heartfelt apology with a short poem and animations.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy to GitHub Pages

This repo includes an `index.html` that runs the Streamlit app entirely in the browser using [stlite](https://github.com/whitphx/stlite) (no server needed).

1. Push this folder to a GitHub repository.
2. Go to **Settings → Pages**.
3. Under **Source**, choose `Deploy from a branch`, select `main` and `/ (root)`.
4. Open the published URL: `https://<username>.github.io/<repo-name>/`

## Files
- `app.py` — Streamlit app (poem, sorry message, animations)
- `index.html` — stlite wrapper for static GitHub Pages hosting
- `requirements.txt` — Python deps for local runs
