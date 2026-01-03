import logging

from agent_base import Agent
from context import SharedContext
from templates import BenefitsBlockTemplate


class BenefitsAgent(Agent):
    name = "BenefitsAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return (
            ctx.has_signal("FACTS_READY")
            and not ctx.has_signal("BENEFITS_BLOCK_READY")
        )

    def act(self, ctx: SharedContext) -> None:
        facts = ctx.get("facts")
        benefits_text = facts.get("benefits", "")
        block = BenefitsBlockTemplate().render(benefits=benefits_text)
        ctx.set("benefits_block", block)
        ctx.publish("BENEFITS_BLOCK_READY")
        logging.info("[BenefitsAgent] BENEFITS_BLOCK_READY published")
