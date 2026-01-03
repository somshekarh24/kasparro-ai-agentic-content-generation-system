from abc import ABC, abstractmethod
from context import SharedContext

class Agent(ABC):
    """Abstract base class for all agents."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Human-readable name used in logs."""

    @abstractmethod
    def can_act(self, ctx: SharedContext) -> bool:
        """Return True if pre-conditions for action are met."""

    @abstractmethod
    def act(self, ctx: SharedContext) -> None:
        """Perform action and publish results/signals to context."""
