import logging
from typing import Any, Dict, Set

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")

class SharedContext:
    """A simple blackboard for agent communication with signals and data storage."""

    def __init__(self):
        # Use separate namespaces for data and signals/events
        self._data: Dict[str, Any] = {}
        self._signals: Set[str] = set()

    # ----- Data CRUD -----
    def set(self, key: str, value: Any) -> None:
        logging.debug("[Context] set %s", key)
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def has(self, key: str) -> bool:
        return key in self._data

    # ----- Signal bus -----
    def publish(self, signal: str) -> None:
        if signal not in self._signals:
            logging.info("[%s] signal published", signal)
        self._signals.add(signal)

    def has_signal(self, signal: str) -> bool:
        return signal in self._signals

    # Utility: readable dump
    def dump(self) -> Dict[str, Any]:
        return {
            "data_keys": list(self._data.keys()),
            "signals": list(self._signals),
        }
