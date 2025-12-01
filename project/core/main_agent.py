"""
Unified orchestration layer for the HealthyLiving multi-agent system.
This file defines run_session(), which becomes the backend callable for
Hugging Face Spaces via project/main_agent.py → run_agent().
"""

from typing import Any, Dict

# Import your agents
from project.agents.evaluator import Evaluator
from project.agents.planner import Planner
from project.agents.worker import PreventiveWorker, SearchWorker

# Memory + logs
from project.memory.session_memory import SessionMemory
from project.core.observability import Observability


# ------------------------------
# GLOBAL SINGLETON INSTANCES
# ------------------------------
_session_memory = SessionMemory()
_planner = Planner(session_memory=_session_memory)
_search_worker = SearchWorker()
_preventive_worker = PreventiveWorker(session_memory=_session_memory)
_evaluator = Evaluator()


# ------------------------------
# PUBLIC ENTRYPOINT
# ------------------------------
def run_session(user_input: str, user_id: str = "user") -> Any:
    """
    Runs a full multi-agent cycle:
      Planner → Search Worker → Preventive Worker → Evaluator

    This is the ONLY function your Hugging Face run_agent() wrapper should call.
    """

    Observability.log_event(
        "session_start",
        "Starting agent pipeline",
        {"user_id": user_id},
    )

    # 1. Planner interprets text → builds plan + parsed lifestyle
    plan = _planner.create_plan(user_input=user_input, user_id=user_id)
    profile = plan["lifestyle_profile"]

    # 2. Worker: Retrieve guidelines (WHO/CDC-style safe summaries)
    guidelines = _search_worker.get_guidelines(lifestyle_profile=profile)

    # 3. Worker: Generate personalized preventive suggestions
    suggestions_payload = _preventive_worker.generate_suggestions(
        user_id=user_id,
        lifestyle_profile=profile,
        guidelines=guidelines,
    )

    # 4. Store latest lifestyle entry to memory
    _session_memory.append_lifestyle_entry(user_id=user_id, lifestyle_profile=profile)

    # 5. Evaluator: Safety filter + final text output
    final_output = _evaluator.evaluate(suggestions_payload)

    Observability.log_event(
        "session_end",
        "Agent pipeline finished",
        {"user_id": user_id},
    )

    return final_output
