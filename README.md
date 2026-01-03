# Kasparro AI – Agentic Content Generation System

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.x-green)

A demonstration of **true multi-agent orchestration** that transforms structured product data into machine-readable content pages (FAQ, product, comparison). This repo now ships with a **user-friendly web interface** so non-technical users can generate files without touching the command line.

---

## ✨ Features

- Autonomous agents coordinated via a blackboard (`SharedContext`).
- Dynamic execution – no static pipelines.
- Generates three JSON files: `faq.json`, `product_page.json`, `comparison_page.json`.
- Minimal Flask UI: enter product details, click *Generate*, download JSON.
- Easily extensible (add new agents, templates, UI fields).

---

## 🗂️ Repository Layout

```
├── agents/                 # All agent classes
├── context.py              # Shared blackboard implementation
├── orchestrator.py         # Agent iteration loop (no business logic)
├── templates.py            # Simple template engine for blocks/pages
├── app.py                  # Flask web server
├── run.py                  # CLI runner (sample pipeline)
├── output/                 # Generated JSON files
├── web_templates/          # Jinja2 HTML templates (Bootstrap-styled)
├── docs/                   # Technical design docs
└── requirements.txt        # Python dependencies
```

---

## 🚀 Quick Start (Web UI)

1. **Clone / move into project directory** (already done).
2. **Install dependencies**

   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Start Flask server**

   ```bash
   python app.py
   ```

   The app runs on `http://localhost:5000/`.

4. **Use the interface**

   - Fill out the product form.
   - Click **Generate Content Pages**.
   - Download or preview the three JSON outputs.

---

## 🛠️ Command-Line Usage

For automation or CI, you can still run the pipeline headless:

```bash
python run.py
```

Files are saved to `./output`.

---

## 🧩 Extending Agents / UI

- **Add a new agent** → implement `Agent` subclass in `agents/`, register it in `app.py` & `run.py`.
- **Add UI fields** → edit `web_templates/index.html` and map them into `app.py` form handler, then store in `SharedContext`.

Because all agents rely on signals and shared context, the orchestrator and existing agents remain untouched.

---

## Screenshots

### product content
 <img src="./IMG-1.png"></img>

### generated content pages
 <img src="./IMG-2.png"></img>

 ### comparision part
 <img src="./IMG-3.png"></img>

 ### faq part
 <img src="./IMG-4.png"></img>

 ### product part
 <img src="./IMG-5.png"></img>
 
## License

MIT © 2026 H Somashekar
