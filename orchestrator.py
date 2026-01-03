import logging
from typing import List

from context import SharedContext
from agent_base import Agent

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

class Orchestrator:
    """Iterates through agents, letting them act when ready until goal reached."""

    def __init__(self, agents: List[Agent], ctx: SharedContext):
        self.agents = agents
        self.ctx = ctx

    def run(self):
        logging.info("[AgentRun] New agent run started")
        while not self.ctx.has_signal("PAGES_READY"):
            progress_made = False
            for agent in self.agents:
                if agent.can_act(self.ctx):
                    logging.info("[%s] executing", agent.name)
                    agent.act(self.ctx)
                    progress_made = True
            if not progress_made:
                # Avoid infinite loop if no agent can act yet (or missing dependency)
                logging.warning(
                    "[Orchestrator] No agents could act in this iteration. Deadlock?"
                )
                break
        if self.ctx.has_signal("PAGES_READY"):
            logging.info("[AgentRun] Goal achieved")
