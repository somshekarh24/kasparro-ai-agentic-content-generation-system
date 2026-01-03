"""Entry point to execute the multi-agent system.

Run with:  python run.py
Outputs JSON files to ./output directory.
"""

import logging
from context import SharedContext
from orchestrator import Orchestrator

from agents.product_understanding import ProductUnderstandingAgent
from agents.question_generation import QuestionGenerationAgent
from agents.benefits_agent import BenefitsAgent
from agents.usage_agent import UsageAgent
from agents.safety_agent import SafetyAgent
from agents.comparison_agent import ComparisonAgent
from agents.page_composer_agent import PageComposerAgent


def main():
    # Raw structured product data (would come from external source in real system)
    raw_product = {
        "Product Name": "GlowBoost Vitamin C Serum",
        "Concentration": "10% Vitamin C",
        "Skin Type": "Oily, Combination",
        "Key Ingredients": "Vitamin C, Hyaluronic Acid",
        "Benefits": "Brightening, Fades dark spots",
        "How to Use": "Apply 2–3 drops in the morning before sunscreen",
        "Side Effects": "Mild tingling for sensitive skin",
        "Price": "₹699",
    }

    ctx = SharedContext()
    ctx.set("raw_product", raw_product)

    agents = [
        ProductUnderstandingAgent(),
        QuestionGenerationAgent(),
        BenefitsAgent(),
        UsageAgent(),
        SafetyAgent(),
        ComparisonAgent(),
        PageComposerAgent(),
    ]

    Orchestrator(agents=agents, ctx=ctx).run()

    # Dump for debugging purposes
    logging.info("Context dump at end: %s", ctx.dump())


if __name__ == "__main__":
    main()
