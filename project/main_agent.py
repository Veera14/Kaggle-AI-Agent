from typing import Any
from project.core.main_agent import run_session


def run_agent(user_input: str) -> Any:
    """
    Hugging Face Spaces entrypoint.
    Must return a serializable object (usually a string or dict).
    """
    return run_session(user_input=user_input, user_id="spaces_user")
