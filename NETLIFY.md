# Publish Ciphermind landing page on Netlify

The **marketing site** is static HTML in [`website/`](website/). The Python API (`ciphermind_server.py`) is **not** deployed to Netlify—you run that locally or on your own server.

## Option A — Drag & drop (fastest)

1. Open [Netlify Drop](https://app.netlify.com/drop) or **Sites → Add site → Deploy manually**.
2. Submit **`ciphermind-netlify.zip`** from the repo root (generated below), **or** zip the **contents** of the `website/` folder so `index.html` is at the root of the zip.
3. Set your site name (e.g. `ciphermind` → `https://ciphermind.netlify.app`).

### Create the zip (Windows)

```powershell
cd C:\Users\Admin\Projects\ciphermind-ai
powershell -ExecutionPolicy Bypass -File scripts\pack-netlify.ps1
```

Upload `ciphermind-netlify.zip`.

## Option B — Git-connected site

1. Push this repo to GitHub/GitLab.
2. Netlify → **Add new site** → **Import an existing project**.
3. Build settings (auto-read from [`netlify.toml`](netlify.toml)):
   - **Publish directory:** `website`
   - **Build command:** (empty or echo — no build)
4. Deploy.

## Option C — Netlify CLI

```bash
npm install -g netlify-cli
cd /path/to/ciphermind-ai
netlify deploy --prod --dir=website
```

## After deploy

| Item | Notes |
|------|--------|
| Live URL | Netlify dashboard → domain settings |
| Custom domain | Netlify → Domain management → Add domain |
| API status pill | On Netlify, shows “Marketing site live…”. Local API check only on localhost or `?api=http://host:8888` |
| HTTPS | Automatic on Netlify |

## Folder layout (publish root)

```
website/
  index.html
  css/site.css
  js/site.js
  assets/ciphermind-logo.svg
  _headers          # used by Netlify when publishing this folder
```

## What not to upload

Do not deploy `ciphermind-env/`, `ciphermind_server.py`, or Docker images to Netlify for this site—they belong on a compute host, not static hosting.

See [DEPLOY.md](DEPLOY.md) for the full API + MCP setup.
