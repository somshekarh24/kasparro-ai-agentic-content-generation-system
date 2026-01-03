import logging
from typing import Dict, Any

from agent_base import Agent
from context import SharedContext


class ProductUnderstandingAgent(Agent):
    name = "ProductAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return not ctx.has_signal("FACTS_READY") and ctx.has("raw_product")

    def act(self, ctx: SharedContext) -> None:
        raw: Dict[str, Any] = ctx.get("raw_product")
        # Normalize keys lower_snake
        facts = {
            "name": raw.get("Product Name"),
            "concentration": raw.get("Concentration"),
            "skin_type": raw.get("Skin Type"),
            "key_ingredients": raw.get("Key Ingredients"),
            "benefits": raw.get("Benefits"),
            "usage": raw.get("How to Use"),
            "side_effects": raw.get("Side Effects"),
            "price": raw.get("Price"),
        }
        ctx.set("facts", facts)
        ctx.publish("FACTS_READY")
        logging.info("[ProductAgent] FACTS_READY published")
