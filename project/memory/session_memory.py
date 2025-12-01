from typing import Any, Dict, List
import datetime


class SessionMemory:
    """
    Simple in-memory store for user lifestyle logs and derived patterns.
    """

    _store: Dict[str, Dict[str, Any]] = {}

    def load_user_state(self, user_id: str) -> Dict[str, Any]:
        """
        Load (or initialize) the user's state.
        """
        state = self._store.get(user_id)
        if state is None:
            state = {"history": []}
            self._store[user_id] = state
        return state

    def append_lifestyle_entry(self, user_id: str, lifestyle_profile: Dict[str, Any]) -> None:
        """
        Append a new lifestyle entry for the user.
        """
        state = self.load_user_state(user_id)
        history = state.setdefault("history", [])
        entry = dict(lifestyle_profile)
        entry["timestamp"] = datetime.datetime.utcnow().isoformat()
        history.append(entry)

    def get_recent_history(self, user_id: str, limit: int = 7) -> List[Dict[str, Any]]:
        """
        Return the user's most recent lifestyle entries.
        """
        state = self.load_user_state(user_id)
        return state.get("history", [])[-limit:]
