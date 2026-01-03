import json
import logging
from pathlib import Path

from agent_base import Agent
from context import SharedContext
from templates import (
    FAQPageTemplate,
    ProductPageTemplate,
    ComparisonPageTemplate,
)

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

class PageComposerAgent(Agent):
    name = "PageAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        required_signals = {
            "BENEFITS_BLOCK_READY",
            "USAGE_BLOCK_READY",
            "SAFETY_BLOCK_READY",
            "QUESTIONS_READY",
            "COMPARISON_READY",
        }
        return required_signals.issubset(ctx.dump()["signals"]) and not ctx.has_signal(
            "PAGES_READY"
        )

    def act(self, ctx: SharedContext) -> None:
        # Assemble FAQ page meeting required five categories
        facts = ctx.get("facts")
        name = facts.get("name")

        qas = [
            {
                "category": "Informational",
                "question": f"What is {name}?",
                "answer": f"{name} is a vitamin-C based skincare serum formulated to {facts.get('benefits', '').lower()}.",
            },
            {
                "category": "Ingredients",
                "question": f"What are the key ingredients in {name}?",
                "answer": f"The key ingredients are {facts.get('key_ingredients')}.",
            },
            {
                "category": "Usage",
                "question": f"How should {name} be used?",
                "answer": facts.get("usage"),
            },
            {
                "category": "Skin Type",
                "question": f"Which skin types can use {name}?",
                "answer": f"It is suitable for {facts.get('skin_type')} skin types.",
            },
            {
                "category": "Safety",
                "question": f"Does {name} have any side effects?",
                "answer": facts.get("side_effects"),
            },
        ]

        faq_page = FAQPageTemplate().render(product_name=name, qas=qas)

        # Product page – build structure as per spec
        def _to_list(val: str) -> list:
            return [x.strip() for x in val.split(",") if x.strip()] if isinstance(val, str) else val

        price_numeric = None
        try:
            price_numeric = int(''.join(c for c in facts.get('price', '') if c.isdigit()))
        except Exception:
            pass

        product_details = {
            "name": facts.get("name"),
            "concentration": facts.get("concentration"),
            "skin_type": _to_list(facts.get("skin_type")),
            "key_ingredients": _to_list(facts.get("key_ingredients")),
            "benefits": _to_list(facts.get("benefits")),
            "how_to_use": facts.get("usage"),
            "side_effects": facts.get("side_effects"),
            "price_inr": price_numeric,
        }

        product_page = ProductPageTemplate().render(
            product_page={
                "page_type": "product",
                "product_details": product_details,
            }
        )

        # Comparison page
        comparison_page = ComparisonPageTemplate().render(
            comparison_page=ctx.get("comparison_page")
        )

        pages = {
            "faq": faq_page,
            "product": product_page,
            "comparison": comparison_page,
        }
        ctx.set("pages", pages)

        # Persist to disk
        (OUTPUT_DIR / "faq.json").write_text(json.dumps(faq_page, indent=2))
        (OUTPUT_DIR / "product_page.json").write_text(
            json.dumps(product_page, indent=2)
        )
        (OUTPUT_DIR / "comparison_page.json").write_text(
            json.dumps(comparison_page, indent=2)
        )

        ctx.publish("PAGES_READY")
        logging.info("[PageAgent] PAGES_READY published")
