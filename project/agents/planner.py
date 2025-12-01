from typing import Any, Dict

from project.core.context_engineering import ContextEngine
from project.core.observability import Observability
from project.memory.session_memory import SessionMemory
from project.tools.tools import calculate_sleep_trend, parse_lifestyle_input


class Planner:
    """
    Planner agent that interprets user input and creates a multi-step plan
    for the downstream agents.
    """

    def __init__(self, session_memory: SessionMemory) -> None:
        self.session_memory = session_memory
        self.context_engine = ContextEngine()
        self.config = self.context_engine.get_planner_config()

    def create_plan(self, user_input: str, user_id: str) -> Dict[str, Any]:
        """
        Build a plan for processing the user's lifestyle description.
        """
        Observability.log_event(
            "planner_start",
            "Planner creating plan",
            {"user_id": user_id},
        )

        lifestyle_profile = parse_lifestyle_input(user_input)
        recent_history = self.session_memory.get_recent_history(user_id)
        trend_info = calculate_sleep_trend(recent_history + [lifestyle_profile])

        plan: Dict[str, Any] = {
            "lifestyle_profile": lifestyle_profile,
            "trend": trend_info,
            "steps": [
                "search_guidelines",
                "generate_suggestions",
                "evaluate_suggestions",
            ],
        }

        Observability.log_event(
            "planner_plan_created",
            "Planner created plan",
            {"user_id": user_id, "plan_steps": plan["steps"]},
        )
        return plan
