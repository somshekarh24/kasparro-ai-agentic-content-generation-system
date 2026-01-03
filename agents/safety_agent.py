import logging

from agent_base import Agent
from context import SharedContext
from templates import SafetyBlockTemplate


class SafetyAgent(Agent):
    name = "SafetyAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return (
            ctx.has_signal("FACTS_READY") and not ctx.has_signal("SAFETY_BLOCK_READY")
        )

    def act(self, ctx: SharedContext) -> None:
        side_effects = ctx.get("facts").get("side_effects", "")
        block = SafetyBlockTemplate().render(side_effects=side_effects)
        ctx.set("safety_block", block)
        ctx.publish("SAFETY_BLOCK_READY")
        logging.info("[SafetyAgent] SAFETY_BLOCK_READY published")
