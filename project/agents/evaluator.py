from typing import Any, Dict, List

from project.core.observability import Observability
from project.tools.tools import safety_check_text


class Evaluator:
    """
    Evaluator agent that ensures suggestions are safe, non-medical,
    and clearly framed as general lifestyle ideas only.
    """

    def __init__(self) -> None:
        pass

    def evaluate(self, suggestions_payload: Dict[str, Any]) -> str:
        """
        Inspect and finalize the response text.
        """
        suggestions: List[str] = suggestions_payload.get("suggestions", [])
        guidelines_summary: str = suggestions_payload.get("guidelines_summary", "")

        combined_text = guidelines_summary + "\n\n"
        combined_text += "\n".join(f"- {s}" for s in suggestions)

        if not safety_check_text(combined_text):
            Observability.log_event(
                "evaluator_safety_block",
                "Potential medical claim detected; using fallback safe response.",
                {},
            )
            return (
                "I can help highlight general lifestyle patterns, but I cannot provide medical "
                "advice, diagnosis, or treatment. For any health concerns, please consider speaking "
                "with a qualified healthcare professional."
            )

        final_response = combined_text + (
            "\n\nThis assistant is for general lifestyle awareness only and does not provide "
            "medical advice. For any health concerns, consider speaking with a qualified "
            "professional."
        )
        return final_response
