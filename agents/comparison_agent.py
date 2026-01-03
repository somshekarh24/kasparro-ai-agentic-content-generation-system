import logging

from agent_base import Agent
from context import SharedContext

FAKE_PRODUCT_B = {
    "name": "GlowBoost Vitamin C Serum",
    "concentration": "10% Vitamin C",
    "skin_type": "Oily, Combination",
    "key_ingredients": "Vitamin C, Hyaluronic Acid",
    "benefits": "Brightening, Fades dark spots",
    "usage": "Apply 2–3 drops in the morning before sunscreen",
    "side_effects": "Mild tingling for sensitive skin",
    "price": "₹699",
}


class ComparisonAgent(Agent):
    name = "ComparisonAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return (
            ctx.has_signal("BENEFITS_BLOCK_READY")
            and ctx.has_signal("USAGE_BLOCK_READY")
            and ctx.has_signal("SAFETY_BLOCK_READY")
            and not ctx.has_signal("COMPARISON_READY")
        )

    def _build_insight(self, title: str, val_a: str, val_b: str, a_name: str, b_name: str) -> str:
        """Generate a very small human-readable insight sentence comparing the two values."""
        # Extremely lightweight heuristics, enough for demo purposes
        if title == "concentration":
            try:
                pct_a = float(''.join(c for c in val_a if c.isdigit() or c == '.'))
                pct_b = float(''.join(c for c in val_b if c.isdigit() or c == '.'))
                higher = a_name if pct_a > pct_b else b_name
                return f"{higher} offers a higher Vitamin C concentration."
            except Exception:
                pass
        elif title == "price":
            try:
                num_a = float(''.join(c for c in val_a if c.isdigit() or c == '.'))
                num_b = float(''.join(c for c in val_b if c.isdigit() or c == '.'))
                cheaper = a_name if num_a < num_b else b_name
                return f"{cheaper} is the more affordable option."
            except Exception:
                pass
        # generic insight using the differing values themselves
        if val_a == val_b:
            return "Both products share the same characteristic."
        return f"{a_name} offers {val_a}, whereas {b_name} provides {val_b}."

    def act(self, ctx: SharedContext) -> None:
        a = ctx.get("facts")
        b = FAKE_PRODUCT_B

        a_name, b_name = a["name"], b["name"]

        products_compared = [a_name, b_name]

        # Prepare comparison summary with insights
        comparison_summary = {}
        attrs = [
            "concentration",
            "skin_type",
            "key_ingredients",
            "benefits",
            "usage",
            "side_effects",
            "price",
        ]
        for attr in attrs:
            val_a = a.get(attr)
            val_b = b.get(attr)
            insight = self._build_insight(attr, val_a, val_b, a_name, b_name)
            comparison_summary[attr] = {
                a_name: val_a,
                b_name: val_b,
                "insight": insight,
            }

        comparison_page = {
            "page_type": "comparison",
            "products_compared": products_compared,
            "comparison_summary": comparison_summary,
        }

        ctx.set("comparison_page", comparison_page)
        ctx.publish("COMPARISON_READY")
        logging.info("[ComparisonAgent] COMPARISON_READY published")
