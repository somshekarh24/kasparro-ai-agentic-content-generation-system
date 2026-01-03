"""Flask web interface for the multi-agent content generation system."""

import json
from pathlib import Path

from flask import Flask, render_template, request, send_file

from context import SharedContext
from orchestrator import Orchestrator

from agents.product_understanding import ProductUnderstandingAgent
from agents.question_generation import QuestionGenerationAgent
from agents.benefits_agent import BenefitsAgent
from agents.usage_agent import UsageAgent
from agents.safety_agent import SafetyAgent
from agents.comparison_agent import ComparisonAgent
from agents.page_composer_agent import PageComposerAgent

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

app = Flask(__name__, template_folder="web_templates", static_folder="static")

AGENT_CLASSES = [
    ProductUnderstandingAgent,
    QuestionGenerationAgent,
    BenefitsAgent,
    UsageAgent,
    SafetyAgent,
    ComparisonAgent,
    PageComposerAgent,
]


def run_pipeline(raw_product: dict) -> dict:
    ctx = SharedContext()
    ctx.set("raw_product", raw_product)

    agents = [cls() for cls in AGENT_CLASSES]
    Orchestrator(agents=agents, ctx=ctx).run()
    pages = ctx.get("pages")
    # Persist each page to output dir (overwrites per run)
    (OUTPUT_DIR / "faq.json").write_text(json.dumps(pages["faq"], indent=2))
    (OUTPUT_DIR / "product_page.json").write_text(json.dumps(pages["product"], indent=2))
    (OUTPUT_DIR / "comparison_page.json").write_text(json.dumps(pages["comparison"], indent=2))
    return pages


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        raw_product = {
            "Product Name": request.form.get("name", ""),
            "Concentration": request.form.get("concentration", ""),
            "Skin Type": request.form.get("skin_type", ""),
            "Key Ingredients": request.form.get("key_ingredients", ""),
            "Benefits": request.form.get("benefits", ""),
            "How to Use": request.form.get("how_to_use", ""),
            "Side Effects": request.form.get("side_effects", ""),
            "Price": request.form.get("price", ""),
        }
        pages = run_pipeline(raw_product)
        return render_template("result.html", pages=pages)

    # GET
    return render_template("index.html")


@app.route("/download/<filename>")
def download_file(filename: str):
    filepath = OUTPUT_DIR / filename
    if filepath.exists():
        return send_file(filepath, as_attachment=True)
    return f"File {filename} not found", 404


if __name__ == "__main__":
    app.run(debug=True)
