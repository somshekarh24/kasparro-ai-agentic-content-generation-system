import logging

from agent_base import Agent
from context import SharedContext
from templates import UsageBlockTemplate


class UsageAgent(Agent):
    name = "UsageAgent"

    def can_act(self, ctx: SharedContext) -> bool:
        return (
            ctx.has_signal("FACTS_READY")
            and not ctx.has_signal("USAGE_BLOCK_READY")
        )

    def act(self, ctx: SharedContext) -> None:
        usage_text = ctx.get("facts").get("usage", "")
        block = UsageBlockTemplate().render(usage=usage_text)
        ctx.set("usage_block", block)
        ctx.publish("USAGE_BLOCK_READY")
        logging.info("[UsageAgent] USAGE_BLOCK_READY published")
