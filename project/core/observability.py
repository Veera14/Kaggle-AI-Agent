from typing import Any, Dict, Optional
from datetime import datetime


class Observability:
    """
    Lightweight observability and logging utilities for the multi-agent system.
    """

    @staticmethod
    def log_event(
        event_type: str,
        message: str,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> None:
        """
        Log a generic event.
        """
        entry = {
            "time": datetime.utcnow().isoformat(),
            "event_type": event_type,
            "message": message,
            "metadata": metadata or {},
        }
        # In a real system, this could integrate with a logging backend.
        print(f"[OBS] {entry}")
