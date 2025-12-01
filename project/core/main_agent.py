from typing import Any, Dict

from project.agents.evaluator import Evaluator
from project.agents.planner import Planner
from project.agents.worker import PreventiveWorker, SearchWorker
from project.core.observability import Observability
from project.memory.session_memory import SessionMemory


_session_memory = SessionMemory()
_planner = Planner(session_memory=_session_memory)
_search_worker = SearchWorker()
_preventive_worker = PreventiveWorker(session_memory=_session_memory)
_evaluator = Evaluator()


def run_session(user_input: str, user_id: str = "default_user") -> str:
    """
    Run a full multi-agent session: Planner -> Workers -> Evaluator.
    """
    Observability.log_event(
        "session_start",
        "Starting HealthyLiving Advisor session",
        {"user_id": user_id},
    )

    plan: Dict[str, Any] = _planner.create_plan(user_input=user_input, user_id=user_id)
    lifestyle_profile: Dict[str, Any] = plan["lifestyle_profile"]

    guidelines = _search_worker.get_guidelines(lifestyle_profile=lifestyle_profile)
    suggestions_payload = _preventive_worker.generate_suggestions(
        user_id=user_id,
        lifestyle_profile=lifestyle_profile,
        guidelines=guidelines,
    )

    _session_memory.append_lifestyle_entry(user_id=user_id, lifestyle_profile=lifestyle_profile)
    final_response = _evaluator.evaluate(suggestions_payload=suggestions_payload)

    Observability.log_event(
        "session_end",
        "Completed HealthyLiving Advisor session",
        {"user_id": user_id},
    )
    return final_response
