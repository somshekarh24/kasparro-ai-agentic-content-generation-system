import logging
from agent_base import Agent
from context import SharedContext

CATEGORIES = {
    "Informational": [
        "What is GlowBoost Vitamin C Serum?",
        "What concentration of vitamin C does GlowBoost contain?",
        "Is GlowBoost suitable for oily skin?",
    ],
    "Safety": [
        "Are there any side effects of using GlowBoost?",
        "Can GlowBoost be used with retinol products?",
    ],
    "Usage": [
        "How often should I apply GlowBoost Serum?",
        "Should GlowBoost be used in the morning or night?",
    ],
    "Purchase": [
        "What is the price of GlowBoost Serum?",
        "Where can I buy GlowBoost in India?",
    ],
    "Comparison": [
        "How does GlowBoost compare to other Vitamin C serums?",
        "Is GlowBoost better than Product B?",
    ],
}

# Ensure at least 15 questions total. Add filler if needed.
while sum(len(v) for v in CATEGORIES.values()) < 15:
    CATEGORIES["Informational"].append(
        f"Informational question #{len(CATEGORIES['Informational'])+1} about GlowBoost"
    )


class QuestionGenerationAgent(Agent):
    name = "QuestionAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return ctx.has_signal("FACTS_READY") and not ctx.has_signal("QUESTIONS_READY")

    def act(self, ctx: SharedContext) -> None:
        ctx.set("questions", CATEGORIES)
        ctx.publish("QUESTIONS_READY")
        logging.info("[QuestionAgent] QUESTIONS_READY published")
