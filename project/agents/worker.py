from typing import Any, Dict, List

from project.memory.session_memory import SessionMemory
from project.tools.tools import (
    generate_chart_config,
    search_guidelines,
    summarize_text,
)


class SearchWorker:
    """
    Worker agent responsible for retrieving preventive lifestyle guidelines
    from trusted-style resources (stubbed).
    """

    def __init__(self) -> None:
        self._config: Dict[str, Any] = {}

    def get_guidelines(self, lifestyle_profile: Dict[str, Any]) -> Dict[str, str]:
        """
        Retrieve contextual guidelines based on the lifestyle profile.
        """
        return search_guidelines(lifestyle_profile)


class PreventiveWorker:
    """
    Worker agent that generates habit-based preventive suggestions using
    guidelines and user history.
    """

    def __init__(self, session_memory: SessionMemory) -> None:
        self.session_memory = session_memory

    def generate_suggestions(
        self,
        user_id: str,
        lifestyle_profile: Dict[str, Any],
        guidelines: Dict[str, str],
    ) -> Dict[str, Any]:
        """
        Use the lifestyle profile, recent history, and guideline snippets to
        suggest small, practical lifestyle adjustments.
        """
        history = self.session_memory.get_recent_history(user_id)
        chart_config = generate_chart_config(history + [lifestyle_profile])

        suggestions: List[str] = []
        sleep_hours = lifestyle_profile.get("sleep_hours")
        diet_quality = lifestyle_profile.get("diet_quality")
        stress_level = lifestyle_profile.get("stress_level")

        if sleep_hours is not None and sleep_hours < 7:
            suggestions.append(
                "You may experiment with gradually moving toward a consistent 7–9 hours of sleep, "
                "for example by going to bed 15–20 minutes earlier over several days."
            )

        if diet_quality == "unhealthy":
            suggestions.append(
                "You could try adding at least one serving of fruit or vegetables to a meal tomorrow "
                "to gently balance your food choices."
            )
        elif diet_quality == "healthy":
            suggestions.append(
                "It looks like you are already including some nutritious foods; you might keep noticing "
                "which choices help you feel your best."
            )

        if stress_level is not None and stress_level >= 3:
            suggestions.append(
                "If stress feels noticeable, even a short break, a brief walk, or a few slow breaths "
                "during the day might be worth trying."
            )

        if not suggestions:
            suggestions.append(
                "You can experiment with small changes, such as a brief walk, a simple wind-down routine "
                "before bed, or jotting down how your day felt, to notice patterns over time."
            )

        guidelines_summary = summarize_text(" ".join(guidelines.values()), max_length=400)

        return {
            "lifestyle_profile": lifestyle_profile,
            "guidelines_summary": guidelines_summary,
            "suggestions": suggestions,
            "chart_config": chart_config,
        }
